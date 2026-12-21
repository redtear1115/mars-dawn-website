#!/usr/bin/env python3
"""Query Google Search Console using an existing OAuth credential file."""

import argparse
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, quote_plus, urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


QUERY_URL = "https://searchconsole.googleapis.com/webmasters/v3/sites/{}/searchAnalytics/query"
TOKEN_URL = "https://oauth2.googleapis.com/token"
ROW_LIMIT = 25000
DIMENSIONS = ("page", "query", "date", "country")
METRICS = ("clicks", "impressions", "ctr", "position")
REFRESH_FIELDS = ("refresh_token", "client_id", "client_secret")


class GSCError(Exception):
    pass


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def parse_date(value):
    try:
        day = date.fromisoformat(value)
        if day.isoformat() == value:
            return day
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("expected a valid date in YYYY-MM-DD format")


def parse_dimensions(value):
    dimensions = [dimension.strip() for dimension in value.split(",")]
    if any(dimension not in DIMENSIONS for dimension in dimensions):
        raise argparse.ArgumentTypeError("choose dimensions from page, query, date, country")
    if len(set(dimensions)) != len(dimensions):
        raise argparse.ArgumentTypeError("each dimension may appear only once")
    return dimensions


def read_credentials():
    try:
        config_dir = os.environ.get("GSC_CONFIG_DIR")
        if config_dir:
            directory = Path(config_dir).expanduser()
        else:
            directory = Path.home() / "Library" / "Application Support" / "mcp-gsc"
        credentials = json.loads((directory / "token.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise GSCError("OAuth token.json is missing. Check GSC_CONFIG_DIR.") from None
    except (ValueError, RecursionError):
        raise GSCError("OAuth token.json contains invalid JSON.") from None
    except (OSError, RuntimeError):
        raise GSCError("Could not read OAuth token.json.") from None
    if not isinstance(credentials, dict):
        raise GSCError("OAuth token.json must contain a JSON object.")
    return credentials


def redact(message, secrets):
    variants = {variant for secret in secrets if isinstance(secret, str) and secret
                for variant in (secret, quote(secret, safe="", errors="surrogatepass"),
                                quote_plus(secret, safe="", errors="surrogatepass"))}
    if variants:
        pattern = "|".join(re.escape(value) for value in sorted(variants, key=len, reverse=True))
        message = re.sub(pattern, "[redacted]", message)
    message = re.sub(r"\bauthorization\s*[:=]\s*(?:bearer\s+)?\S+", "[redacted]", message,
                     flags=re.IGNORECASE)
    return " ".join(message.split())


def http_error_detail(error, secrets):
    try:
        with error:
            payload = json.load(error)
    except (ValueError, OSError, HTTPException, RecursionError):
        payload = None
    if isinstance(payload, dict):
        detail = payload.get("error")
        if isinstance(detail, dict):
            detail = detail.get("message")
        elif isinstance(payload.get("error_description"), str):
            detail = payload["error_description"]
        if isinstance(detail, str) and detail.strip():
            return redact(detail, secrets)
    if 300 <= error.code < 400:
        return "Redirect refused."
    return "No JSON error message returned."


def post_json(opener, request, operation, secrets):
    try:
        with opener.open(request, timeout=30) as response:
            payload = json.load(response)
    except HTTPError as error:
        detail = http_error_detail(error, secrets)
        raise GSCError(f"{operation} failed (HTTP {error.code}). {detail}") from None
    except (OSError, HTTPException):
        raise GSCError(f"{operation} failed due to a network error.") from None
    except (ValueError, RecursionError):
        raise GSCError(f"{operation} returned invalid JSON.") from None
    if not isinstance(payload, dict):
        raise GSCError(f"{operation} returned an unexpected JSON response.")
    return payload


def is_access_token(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9._~+/-]+=*", value) is not None


def access_token(opener, credentials, secrets):
    token = credentials.get("token")
    if is_access_token(token):
        expiry = credentials.get("expiry")
        if expiry is None:
            return token
        try:
            if expiry.endswith("Z"):
                expiry = expiry[:-1] + "+00:00"
            expires_at = datetime.fromisoformat(expiry)
        except (AttributeError, ValueError):
            raise GSCError("OAuth token.json has an invalid expiry.") from None
        if expires_at.tzinfo is None:
            expires_at = expires_at.replace(tzinfo=timezone.utc)
        if expires_at > datetime.now(timezone.utc):
            return token

    form = {field: credentials.get(field) for field in REFRESH_FIELDS}
    if any(not isinstance(value, str) or not value for value in form.values()):
        raise GSCError("OAuth refresh requires refresh_token, client_id and client_secret in token.json.")
    form["grant_type"] = "refresh_token"
    try:
        body = urlencode(form).encode("ascii")
    except UnicodeError:
        raise GSCError("OAuth refresh fields in token.json contain invalid text.") from None
    request = Request(TOKEN_URL, data=body, method="POST",
                      headers={"Content-Type": "application/x-www-form-urlencoded"})
    payload = post_json(opener, request, "OAuth refresh", secrets)
    token = payload.get("access_token")
    if not is_access_token(token):
        raise GSCError("OAuth refresh returned no usable access token.")
    return token


def query_rows(opener, site, params, token, secrets):
    url = QUERY_URL.format(quote(site, safe=""))
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    dimensions = params["dimensions"]
    rows = []
    while True:
        page_params = dict(params, startRow=len(rows))
        request = Request(url, data=json.dumps(page_params).encode("utf-8"),
                          headers=headers, method="POST")
        page = post_json(opener, request, "Search Analytics query", secrets).get("rows", [])
        if not isinstance(page, list):
            raise GSCError("Search Analytics query returned invalid rows.")
        for item in page:
            keys = item.get("keys") if isinstance(item, dict) else None
            if not isinstance(keys, list) or len(keys) != len(dimensions):
                raise GSCError("Search Analytics query returned a row with unexpected dimension keys.")
            row = {name: keys[index] for index, name in enumerate(dimensions)}
            row.update({metric: item.get(metric) for metric in METRICS})
            rows.append(row)
        if len(page) < ROW_LIMIT:
            return rows


def print_table(dimensions, rows):
    columns = (*dimensions, *METRICS)
    print(*columns, sep="\t", file=sys.stderr)
    for row in rows:
        values = ("-" if row[column] is None else row[column] for column in columns)
        print(*values, sep="\t", file=sys.stderr)
    print(f"Rows: {len(rows)}", file=sys.stderr)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", required=True, help="Search Console property, e.g. sc-domain:example.com")
    parser.add_argument("--start", type=parse_date, help="YYYY-MM-DD (default: 27 days before --end)")
    parser.add_argument("--end", type=parse_date, help="YYYY-MM-DD (default: today in America/Los_Angeles)")
    parser.add_argument("--dimensions", type=parse_dimensions, default="page",
                        help="comma-separated page, query, date, country (default: page)")
    parser.add_argument("--scope", choices=("generativeAi", "overall", "none"), default="generativeAi")
    parser.add_argument("--data-state", choices=("all", "final"), default="all")
    args = parser.parse_args(argv)
    if args.scope == "generativeAi" and "query" in args.dimensions:
        parser.error("the query dimension is unavailable with --scope generativeAi")

    try:
        end = args.end or datetime.now(ZoneInfo("America/Los_Angeles")).date()
        start = args.start or end - timedelta(days=27)
    except ZoneInfoNotFoundError:
        parser.error("America/Los_Angeles time zone data is unavailable. Supply --end explicitly.")
    except OverflowError:
        parser.error("--end is too early for a default --start. Supply --start explicitly.")
    if start > end:
        parser.error("--start must be on or before --end")

    params = {
        "startDate": start.isoformat(),
        "endDate": end.isoformat(),
        "dimensions": args.dimensions,
        "type": "web",
        "dataState": args.data_state,
        "rowLimit": ROW_LIMIT,
        "startRow": 0,
    }
    if args.scope != "none":
        params["scope"] = args.scope

    try:
        credentials = read_credentials()
        secrets = [credentials.get(field) for field in ("token", "refresh_token", "client_secret")]
        opener = build_opener(NoRedirects())
        token = access_token(opener, credentials, secrets)
        rows = query_rows(opener, args.site, params, token, [*secrets, token])
    except GSCError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(json.dumps({"request": {"siteUrl": args.site, **params}, "rows": rows}, ensure_ascii=False))
    print_table(args.dimensions, rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
