import io
import json
import os
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timezone
from email.message import Message
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs
from urllib.request import HTTPSHandler, build_opener
from urllib.response import addinfourl

import gsc_generative_ai as gsc


SITE = "https://example.test/docs/"
QUERY_URL = ("https://searchconsole.googleapis.com/webmasters/v3/sites/"
             "https%3A%2F%2Fexample.test%2Fdocs%2F/searchAnalytics/query")
ARGS = ["--site", SITE, "--end", "2026-11-30"]
CREDENTIALS = {
    "token": "fake-access-token",
    "refresh_token": "fake-refresh-token",
    "client_id": "fake-client-id",
    "client_secret": "fake-client+secret",
    "expiry": "2099-01-01T00:00:00Z",
    "token_uri": "https://ignored.example.test/token",
}


def response(payload):
    return io.BytesIO(json.dumps(payload).encode("utf-8"))


def http_error(status, payload):
    return HTTPError(QUERY_URL, status, "unused reason", Message(), response(payload))


class GSCTest(unittest.TestCase):
    def setUp(self):
        self.enter(patch.dict(os.environ, {"GSC_CONFIG_DIR": "/fake/config dir"}, clear=True))
        self.read = self.enter(patch.object(Path, "read_text", autospec=True))
        self.read.return_value = json.dumps(CREDENTIALS)
        self.write = self.enter(patch.object(Path, "write_text", autospec=True))
        self.build = self.enter(patch.object(gsc, "build_opener"))
        self.open = self.build.return_value.open
        self.open.return_value = response({})
        self.https_open = self.enter(patch.object(HTTPSHandler, "https_open", autospec=True))
        self.https_open.side_effect = AssertionError("unexpected HTTPS call")
        self.addCleanup(self.write.assert_not_called)

    def enter(self, patcher):
        value = patcher.start()
        self.addCleanup(patcher.stop)
        return value

    def run_cli(self, args=None):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            try:
                result = gsc.main(ARGS if args is None else args)
            except SystemExit as error:
                result = error.code
        return result, out.getvalue(), err.getvalue()

    def request(self, index=0):
        return self.open.call_args_list[index].args[0]

    def assert_failure(self, result, message):
        code, out, err = result
        self.assertNotEqual(code, 0)
        self.assertEqual(out, "")
        self.assertIn(message, err)
        self.assertEqual(len(err.splitlines()), 1)
        for secret in (CREDENTIALS["token"], CREDENTIALS["refresh_token"],
                       CREDENTIALS["client_secret"], "fake-new-token", "Authorization"):
            self.assertNotIn(secret, err)
        return err

    def test_default_request_and_position_when_missing(self):
        row = {"keys": ["https://example.test/docs/"], "clicks": 0, "impressions": 8, "ctr": 0}
        self.open.return_value = response({"rows": [row]})
        code, out, err = self.run_cli()
        self.assertEqual(code, 0)
        self.read.assert_called_once_with(Path("/fake/config dir/token.json"), encoding="utf-8")
        self.open.assert_called_once()
        request = self.request()
        self.assertEqual(request.full_url, QUERY_URL)
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(request.get_header("Authorization"), "Bearer fake-access-token")
        self.assertEqual(request.get_header("Content-type"), "application/json")
        params = {
            "startDate": "2026-11-03", "endDate": "2026-11-30", "dimensions": ["page"],
            "type": "web", "scope": "generativeAi", "dataState": "all",
            "rowLimit": 25000, "startRow": 0,
        }
        self.assertEqual(json.loads(request.data), params)
        self.assertEqual(json.loads(out), {
            "request": {"siteUrl": SITE, **params},
            "rows": [{"page": row["keys"][0], "clicks": 0, "impressions": 8,
                      "ctr": 0, "position": None}],
        })
        self.assertEqual(err, "page\tclicks\timpressions\tctr\tposition\n"
                              "https://example.test/docs/\t0\t8\t0\t-\nRows: 1\n")

    def test_default_end_uses_los_angeles_date_and_default_token_directory(self):
        instant = datetime(2026, 12, 1, 3, tzinfo=timezone.utc)
        self.enter(patch.object(gsc, "datetime", wraps=datetime)).now.side_effect = instant.astimezone
        del os.environ["GSC_CONFIG_DIR"]
        self.enter(patch.object(Path, "home", return_value=Path("/fake/home")))
        code, out, err = self.run_cli(["--site", "sc-domain:example.test"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["request"]["endDate"], "2026-11-30")
        self.assertEqual(json.loads(out)["request"]["startDate"], "2026-11-03")
        self.assertIn("/sites/sc-domain%3Aexample.test/", self.request().full_url)
        self.read.assert_called_once_with(
            Path("/fake/home/Library/Application Support/mcp-gsc/token.json"), encoding="utf-8")

    def test_invalid_arguments_stop_before_authentication(self):
        cases = [
            (["--dimensions", "page,query"], "query dimension is unavailable"),
            (["--dimensions", "page,device"], "choose dimensions"),
            (["--dimensions", "page,page"], "each dimension may appear only once"),
            (["--start", "2026-1-03"], "valid date in YYYY-MM-DD format"),
            (["--start", "2026-12-01"], "--start must be on or before --end"),
        ]
        for args, message in cases:
            with self.subTest(args=args):
                code, out, err = self.run_cli(ARGS + args)
                self.assertNotEqual(code, 0)
                self.assertEqual(out, "")
                self.assertIn(message, err)
        self.read.assert_not_called()
        self.build.assert_not_called()

    def test_scope_none_omits_field_and_zero_rows_succeed(self):
        code, out, err = self.run_cli(ARGS + ["--scope", "none", "--dimensions", "query"])
        self.assertEqual(code, 0)
        self.assertNotIn("scope", json.loads(self.request().data))
        document = json.loads(out)
        self.assertNotIn("scope", document["request"])
        self.assertEqual(document["rows"], [])
        self.assertIn("Rows: 0", err)

    def test_pagination_continues_after_full_page(self):
        first = {"keys": ["twn", "first"], "clicks": 1, "impressions": 2, "ctr": 0.5, "position": 3}
        last = dict(first, keys=["jpn", "last"], position=4)
        self.open.side_effect = [response({"rows": [first] * 25000}), response({"rows": [last]})]
        args = ARGS + ["--scope", "overall", "--dimensions", "country, query",
                       "--data-state", "final", "--start", "2026-10-01"]
        code, out, err = self.run_cli(args)
        self.assertEqual(code, 0)
        self.assertEqual(self.open.call_count, 2)
        first_params, second_params = (json.loads(self.request(i).data) for i in range(2))
        self.assertEqual(second_params, dict(first_params, startRow=25000))
        self.assertEqual(first_params["rowLimit"], 25000)
        self.assertEqual(first_params["startRow"], 0)
        self.assertEqual(first_params["dataState"], "final")
        self.assertEqual(first_params["scope"], "overall")
        self.assertEqual(first_params["startDate"], "2026-10-01")
        rows = json.loads(out)["rows"]
        self.assertEqual(len(rows), 25001)
        self.assertEqual(rows[-1], {"country": "jpn", "query": "last", "clicks": 1,
                                    "impressions": 2, "ctr": 0.5, "position": 4})
        self.assertTrue(err.endswith("Rows: 25001\n"))

    def test_refreshes_missing_or_expired_token(self):
        for token, expiry in (
            (None, None),
            ("fake-access-token", "2000-01-01T00:00:00Z"),
            ("fake-access-token", "2000-01-01T00:00:00+00:00"),
            ("fake-access-token", "2000-01-01T00:00:00"),
        ):
            with self.subTest(has_token=token is not None, expiry=expiry):
                self.read.return_value = json.dumps(dict(CREDENTIALS, token=token, expiry=expiry))
                self.open.reset_mock()
                self.open.side_effect = [response({"access_token": "fake-new-token"}), response({})]
                code, out, err = self.run_cli()
                self.assertEqual(code, 0)
                self.assertNotIn("fake-new-token", out + err)
                self.assertEqual(self.open.call_count, 2)
                refresh = self.request()
                self.assertEqual(refresh.full_url, "https://oauth2.googleapis.com/token")
                self.assertEqual(refresh.get_method(), "POST")
                self.assertEqual(refresh.get_header("Content-type"), "application/x-www-form-urlencoded")
                self.assertEqual(parse_qs(refresh.data.decode("ascii")), {
                    "grant_type": ["refresh_token"], "refresh_token": ["fake-refresh-token"],
                    "client_id": ["fake-client-id"], "client_secret": ["fake-client+secret"],
                })
                self.assertEqual(self.request(1).get_header("Authorization"), "Bearer fake-new-token")

    def test_missing_and_bad_credentials(self):
        self.read.side_effect = FileNotFoundError("fake path and fake-access-token")
        self.assert_failure(self.run_cli(), "token.json is missing")
        self.read.side_effect = None
        self.read.return_value = 'invalid JSON with "fake-client+secret"'
        self.assert_failure(self.run_cli(), "token.json contains invalid JSON")
        self.build.assert_not_called()

    def test_refresh_http_failure_is_redacted_and_stops_query(self):
        self.read.return_value = json.dumps(dict(CREDENTIALS, token=None))
        self.open.side_effect = http_error(400, {
            "error": "invalid_grant",
            "error_description": "Grant expired\nfake-refresh-token fake-client%2Bsecret",
        })
        err = self.assert_failure(self.run_cli(), "OAuth refresh failed (HTTP 400). Grant expired")
        self.assertNotIn("fake-client%2Bsecret", err)
        self.open.assert_called_once()

    def test_api_http_failure_redacts_old_and_new_tokens(self):
        self.read.return_value = json.dumps(dict(CREDENTIALS, expiry="2000-01-01T00:00:00Z"))
        self.open.side_effect = [response({"access_token": "fake-new-token"}), http_error(403, {
            "error": {"message": "Permission denied. Authorization: Bearer fake-new-token\n"
                                 "fake-access-token fake-client+secret"},
        })]
        self.assert_failure(self.run_cli(), "Search Analytics query failed (HTTP 403). Permission denied.")

    def test_network_error_uses_safe_message(self):
        self.open.side_effect = URLError("fake-access-token")
        self.assert_failure(self.run_cli(), "Search Analytics query failed due to a network error")

    def test_redirect_does_not_send_a_second_request(self):
        self.build.side_effect = build_opener
        other_host = "https://elsewhere.example.test/collect"
        for status in (302, 303, 307, 308):
            with self.subTest(status=status):
                headers = Message()
                headers["Location"] = other_host
                redirected = addinfourl(io.BytesIO(b""), headers, QUERY_URL, code=status)
                redirected.msg = "Redirect"
                self.https_open.reset_mock()
                self.https_open.side_effect = [redirected]
                self.assert_failure(self.run_cli(), f"HTTP {status}). Redirect refused.")
                self.https_open.assert_called_once()
                request = self.https_open.call_args.args[1]
                self.assertEqual(request.full_url, QUERY_URL)
                self.assertEqual(request.get_header("Authorization"), "Bearer fake-access-token")


if __name__ == "__main__":
    unittest.main()
