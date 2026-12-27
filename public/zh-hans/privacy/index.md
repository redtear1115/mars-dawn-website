# 隐私政策

Mac、iPhone 和 iPad 上的 Markdown App MarsDawn 如何处理你的信息。

最后更新：2026-12-20

> **MarsDawn app 默认不收集任何关于你的数据**。没有账户，也没有广告。可选的使用统计默认关闭，除非你选择“共享”才会开启；你的文稿与设置都留在你的设备上。

## 这个网站

App 和这个网站是两件事。网站的分析设置不会套用到 App，App 默认不收集数据（App 内可选的使用统计说明见下文）。会记下网站访问的，只有 marsdawn.southern-light.dev。

这个网站使用通过**Google Tag Manager**载入的**Google Analytics 4**。每位访客一开始的分析状态都是拒绝：Google 的同意模式只会发送一个没有 cookie、不含任何持续性标识符的连接，直到你在横幅中选择“接受”为止。选择“拒绝”，或是不做选择，都会维持这个状态；如果先前选过“接受”后又改选“拒绝”，分析会立即关闭，下面提到的 cookie 也会被移除。你可以随时用每一页页脚的“Cookie 设置”链接改变选择；这个选择只存在你浏览器的本地存储里，不是我们设下的 cookie。团队成员也可以通过网址参数，在自己浏览器的本地存储中存入内部标记，让网站不载入 Google Tag Manager，也不发送分析请求；普通访客没有这个标记，不受影响。

一旦你点击接受，Google Analytics 就会设置自己的 cookie（`_ga` 与 `_ga_<衡量 ID>`），并记录：

- **页面浏览与来源网址**。被浏览的页面，以及浏览器有发送来源网址时的那个网址。
- **大致位置、设备与浏览器**。由你的 IP 地址推算出的粗略位置（最多到城市级别）、设备类型、操作系统与浏览器，都不足以用来识别你是谁。
- **经由本站离开的点击与滚动**。Google Analytics 的增强型衡量会记录离开本站的点击（例如前往 Mac App Store 的链接），以及你在页面上滚动的程度。
- **IP 地址**。Google Analytics 4 不会记录或保存 IP 地址。
- **不会记录的**。没有账户，因为这个网站不需要账户。没有你的文稿，也没有你打的字。没有跨站广告，也不会建立你的个人档案。App 向 `/themes/` 索取主题文件的请求会被跳过，不会送出。`/themes/new/` 和 `/themes/gallery/` 的主题模拟器与主题图库完全在你的浏览器里运行，也不会把主题数据发送给 Google Analytics。
- **保留期限**。Google 会保留这些数据 14 个月，之后删除。
- **数据处理地点**。Google Tag Manager 与 Google Analytics 由 Google 运营；你的数据可能会在美国及 Google 运营所在的其他国家处理。
- **主机**。网站放在 Cloudflare 上。和任何主机一样，它在响应请求时会看到你的 IP 地址。那是主机自己的日志，不是上面的分析。

## App 内可选的使用统计

MarsDawn app 默认不收集任何使用数据。在提供可选“使用统计”的版本中（自 iOS 1.1.0 与 Mac 1.2.4 起），除非你在同意提示中选择“共享”，或在设置中开启“共享使用统计”，否则收集一律保持关闭。选择“不共享”、关闭提示或忽略提示，都不会收集任何数据，也不影响任何功能。

你随时可以在设置中更改选择（Mac 为“MarsDawn › 设置… › 隐私”，iPhone 与 iPad 为首页的“设置”按钮）。关闭“共享使用统计”后会立即停止收集，重置设备上的分析标识符与相关数据，并清除设备本地用来判断是否重新打开文稿的阅读记录。已发送的数据不会因此删除。

开启“共享使用统计”后，MarsDawn 会通过 **Google Analytics for Firebase** 记录：

- **功能使用与文稿类型**。高层级事件，例如打开或阅读文稿（以大致的使用时间与滚动深度区间计算）、使用大纲、查找或链接、AI 交接操作（操作类别、所选的 AI 助手与行数区间，不含文字内容）、导出 PDF、打印、共享、试用或购买流程、打开失败，并记录文稿类型（`md`、`pdf`、`html`、`json`、`yaml`、`txt`、`image` 或 `other`）。
- **在设备上推算出的信号**。文稿从哪里打开（例如访达、边栏或命令行）；之前是否打开过、之后有没有更改；距离上次修改多久（区间）；看起来是不是代理的产出（位于 `.claude/plans` 文件夹、由 `marsdawn` 命令行工具打开、打开前一分钟内刚修改过，或用“从剪贴板新建”创建）；打开期间是否被更改、你之后有没有查看；以及代理产出是否有你看过并处理过的迹象（例如用了“拷贝给 AI”，或用大纲、查找跳读后继续阅读），附上距离文件写入多久（区间）。同一次阅读的事件共用一个为那次阅读随机生成的 ID。这些都不含文件名、路径或内容。
- **Firebase 自动事件**。Firebase 也可能自行记录一些基本事件，例如首次打开、会话开始，以及 App 或操作系统更新。
- **App 与设备环境**。App 版本、平台（`mac` 或 `ios`）、设备型号与操作系统版本。
- **随机 App 标识符**。由 Firebase 随机生成的 App 实例标识符，不会关联到你的身份或 Apple 账户。
- **大致地区**。由你的 IP 地址推算出的粗略地区。Google Analytics 后台的“精细位置和设备数据收集”开关已关闭。
- **购买与授权状态**。大致的授权状态（`trial`、`unlocked` 或 `expired`）以及试用、购买或恢复购买事件；付款信息只由 Apple 处理。
- **永远不会收集的**。MarsDawn 永远不会收集文稿内容、文件名、文件路径、剪贴板文本，或你输入的任何文字；不用于广告，也不跨 App 追踪。
- **保留期限与处理地点**。Google 会保留这些数据 14 个月，之后删除。Google Analytics for Firebase 由 Google 运营；数据可能会在美国及 Google 运营所在的其他国家处理。

**留在设备上的阅读记录**。开启“共享使用统计”期间，为了判断同一份文稿是否重新打开或有没有更改，MarsDawn 会在设备上为最多 500 个打开过的文件保留记录：加盐的 SHA-256 路径哈希，以及文件大小、修改时间和你上次打开它的时间。只有路径会做哈希。MarsDawn 不会发送盐值、哈希、文件大小或确切时间。和其他 App 设置一样，这份记录可能包含在设备备份里。

## 上市问卷

2026 年 10 月 26 日到 11 月 8 日，MarsDawn 在 Google 表单上进行一份简短问卷。当时是否填写由你决定，问卷期间 App 本身不收集任何数据。

- **收集什么。** 你的回答和你填写的电子邮件地址，其他都不收集。
- **电子邮件。** 用来向最先填写的 500 位发送兑换码。如果没有勾选新版本通知，会在兑换码发出后 30 天内删除；如果勾选了，只会用来发送 MarsDawn 的新版本通知，每封邮件都可以一键退订，保留到你退订为止。
- **回答。** 问卷截止后会与电子邮件分开保存，可能以匿名、汇总的方式出现在公开的结果摘要里。
- **不分享、不出售**，也不会用于其他用途。
- **存储在哪里。** 回复由 Google 表单存储在 Google，适用 Google 的隐私政策。
- **删除。** 想提前删除你的回复或电子邮件地址，请写信到 support@southern-light.dev。

## 留在你 Mac 上的东西

- **你的文稿**。MarsDawn 只读写你打开、保存或选择的文件与文件夹，App 不会把它们上传到任何地方。
- **你的设置**。外观、预览主题、窗口布局和图片偏好，都存在 App 自己的偏好设置里。
- **你授权的文件夹**。当你让 MarsDawn 显示某个文件夹里的图片或网页文件，或选择笔记文件夹时，App 会保存 macOS 书签，以便之后再次打开。你在侧边栏打开的文件夹，MarsDawn 会保持可读写，直到你在设置中移除为止，而不只是在那个窗口开着的时候。你随时可以到 MarsDawn › 设置… 移除。

## MarsDawn 什么时候会连上网络

MarsDawn 可以完全离线使用，只有在**你自己选择时**，才会为引用网络内容的文稿、你粘贴到“打开 URL…”的链接、主题图库，或在你开启使用统计后发送统计数据而连网。文稿方面：

- **Markdown 文稿**。网络图片默认不加载，只有在你按下预览中的“载入图像”、选择“显示 › 载入网络图像”，或在设置中打开“自动载入网络图像”后才会加载。把图片下载到文稿文件夹是另一个命令，说明见下方。Markdown 文稿引用的其他网络内容一律不加载。
- **HTML 文稿**。HTML 文稿打开时是静态的：它的代码不会运行，也不会从网络加载任何东西。如果文稿含有可以运行的代码，你可以针对这份文稿选择“显示 › 运行这份文稿”。之后它的代码会一直运行，直到你停止它、文稿重新加载，或关闭窗口为止。这个选择不会被记住，也不是一项设置。运行期间，这份文稿可以通过网络发送数据，并读取它所在文件夹及其子文件夹中的图片、样式表、字体与媒体文件。运行的代码可能包含文稿从 https 网站下载的部分，这些部分不在文件里，随时可能改变。这些网站看得到下载请求，就像浏览任何网站一样。来自 http 地址的代码不会运行。

MarsDawn 只通过 https 加载网络内容。http 地址一律不会加载，任何设置都无法打开，MarsDawn 也不会自动改写成 https。在 Markdown 文稿中，预览会以占位图标代替。

加载网络内容时，你的 Mac 会直接向存放内容的服务器发出请求。和所有网络请求一样，这些服务器会看到你的 IP 地址与请求的内容。MarsDawn 的开发者不会收到任何这类信息。

在预览中点击的链接会用你的默认浏览器打开，适用该浏览器的隐私做法。音频与视频不会自动播放。

如果你选择“编辑 › 将网络图像下载到文稿文件夹…”（Mac，1.2.4 版起），并在列出主机的对话框中点按“下载”，MarsDawn 会直接向存放图片的网站下载 Markdown 文稿里链接的 https 网络图片，不经过任何 MarsDawn 服务器。每张图片都按文稿里写的地址请求。重定向最多跟随三次，而且只限 https 地址；重定向可能连到列表上没有的主机。点按“下载”之前，这个命令不会下载任何东西。MarsDawn 不会在请求里加上账号、cookie、已存储的密码、标识符或其他文稿数据，也不会登录任何网站。请求会表明自己来自 MarsDawn；和所有网络请求一样，收到请求的服务器会看到你的 IP 地址与请求的内容。下载到的图片会存到文稿旁的 `assets` 文件夹，文稿里这些图片的链接会改为指向存下来的文件。

如果你选择“文件 › 打开 URL…”（Mac，1.2.5 版起），粘贴公开的 https 链接并点按“打开”，MarsDawn 会直接向存放内容的网站下载这份 Markdown，不经过任何 MarsDawn 服务器。GitHub、Gist、GitLab、Bitbucket 和 HackMD 的文件或笔记页面链接，会改向该服务的原始文本地址下载。重定向最多跟随三次，而且只限 https 地址。点按“打开”之前不会下载任何东西，MarsDawn 也不会保存这个链接。MarsDawn 不会在请求里加上账号、cookie、已存储的密码、标识符或文稿数据，也不会登录任何网站。请求会表明自己来自 MarsDawn；和所有网络请求一样，收到请求的服务器会看到你的 IP 地址与请求的内容。

如果你打开“设置 › 外观 › 获取更多主题…”、选择“检查主题更新”，或安装、更新主题，MarsDawn 会从 marsdawn.southern-light.dev 下载主题列表、预览图与主题文件。主题只会在这些下载时自动更新，不会在后台更新。这些请求不带账号、标识符、cookie 或文稿数据；和所有网络请求一样，我们的主机 Cloudflare 会看到你的 IP 地址与被请求的文件。“举报主题…”不会从 App 发出任何请求，只会在你的浏览器或邮件 App 中打开 GitHub 或电子邮件链接。

## Siri、快捷指令和 Spotlight

MarsDawn 提供 Siri、快捷指令 App 和 Spotlight 可用的动作，例如添加文稿或加入笔记。使用时，你提供的文本会交给你 Mac 上的 MarsDawn，并只存到动作指定的位置（新文稿，或你所选笔记文件夹中的 `Inbox.md`）。对 Siri 说的话由 Apple 依 [Apple 隐私政策](https://www.apple.com/legal/privacy/) 处理。

## 导出 PDF 和打印

导出 PDF 和打印都在你的 Mac 上完成。PDF 存在你选择的位置，打印则通过 macOS 送到你选的打印机。

## marsdawn 命令行工具

另外发布、可自由选用的 `marsdawn` 命令行工具，同样完全在你的 Mac 上运行：只读取你指定的 Markdown 文件，并写出你要求的 PDF。只有在加上 `--allow-remote-images` 时才会加载网络图片。

## 儿童

MarsDawn app 默认不向任何人收集数据，包括儿童。即使开启可选的使用统计，App 也不会收集账户、姓名或个人资料，只会记录上述使用统计数据。网站上记下的访问不是账户，也不用来辨认任何人。

## 购买

MarsDawn 通过 App Store 销售（Mac、iPhone 和 iPad），付款由 Apple 依其条款处理，开发者不会取得你的付款信息。

## 政策变更

如果 MarsDawn 未来处理数据的方式有所改变，本页会在该版本推出前更新，页面顶部的日期也会一并更改。

## 联系我们

隐私相关问题：[support@southern-light.dev](mailto:support@southern-light.dev)

## 其他页面

- [MarsDawn](https://marsdawn.southern-light.dev/zh-hans/index.md): 检查代理写的 Markdown、JSON、YAML：Mac 原生 app，实时预览、Mermaid、KaTeX、快速查看、PDF。免费试用，之后一次 USD 4.99。
- [功能一览](https://marsdawn.southern-light.dev/zh-hans/features/index.md): Mac 原生的 Markdown、JSON、YAML 编辑器：实时预览、Mermaid 与数学公式、主题，导出和打印的页面可拿去开会或存档。
- [你写的内容留在你的 Mac 上](https://marsdawn.southern-light.dev/zh-hans/yours/index.md): MarsDawn 不需要账户，没有同步，也没有云端。你的 Markdown 文稿留在你的 Mac 上，就在你选的文件和文件夹里。
- [免费试用，买一次就好](https://marsdawn.southern-light.dev/zh-hans/pay-once/index.md): MarsDawn 免费下载。先免费试用 14 天，之后花 USD 4.99 解锁一次就好。没有订阅，也不需要账户。
- [打印与 PDF](https://marsdawn.southern-light.dev/zh-hans/pdf/index.md): 在 Mac 上先预览，再把 Markdown 打印或存储为 PDF；有文稿、手册、讲义三种布局，Mermaid 图表和代码高亮都会保留。
- [为 Mac 而做](https://marsdawn.southern-light.dev/zh-hans/native/index.md): 真正的 Mac app：原生窗口与标签页、自动保存、版本记录、在访达用快速查看预览 Markdown，文本编辑器的操作和 Mac 上其他 app 一致。
- [MarsDawn 做不到的事](https://marsdawn.southern-light.dev/zh-hans/limits/index.md): 没有同步、iPhone 和 iPad 上不能编辑、没有插件、不需要账户；可以换主题，但不能自定义 CSS。购买前先知道。
- [支持](https://marsdawn.southern-light.dev/zh-hans/support/index.md): MarsDawn（macOS Markdown 编辑器）的使用说明与联系方式。
- [Mac 上怎么打开 md 文件](https://marsdawn.southern-light.dev/zh-hans/view-markdown-on-mac/index.md): Mac 上怎么打开 md 文件：双击、设为默认 App、在访达用快速查看。AI 代理写出来的 .md，也可以用 MarsDawn 打开，读排好版的页面。
- [在 Mac 上预览 Mermaid](https://marsdawn.southern-light.dev/zh-hans/mermaid-preview-mac/index.md): 在 Mac 上预览 Mermaid 图表：源代码旁边实时画出来，快速查看和导出 PDF 也看得到。图表写错时，会显示那张图的源代码和错误信息。
- [Markdown 数学公式](https://marsdawn.southern-light.dev/zh-hans/markdown-math-preview-mac/index.md): Markdown 里的数学公式用 $ 和 $$ 写，MarsDawn 在 Mac 上画出来。哪些写法可以、\(…\) 会显示成什么，附一段让代理改写的提示词。
- [Markdown 快速查看](https://marsdawn.southern-light.dev/zh-hans/quicklook/index.md): MarsDawn 的快速查看让你在访达按空格键就能看到排版后的 Markdown，Mermaid 图表、KaTeX 数学公式和代码高亮都在。试用期结束后，快速查看照常可用。
- [拷贝给 AI](https://marsdawn.southern-light.dev/zh-hans/copy-for-ai/index.md): 选中文本，连同文件路径和行号一起拷贝，粘贴到 Claude Code 或任何代理。在 Mac 上就能做，不用打开 IDE，也不用装插件。
- [从 HackMD 搬到 Mac](https://marsdawn.southern-light.dev/zh-hans/from-hackmd/index.md): 把 HackMD 笔记下载成 .md，在 Mac 上用 MarsDawn 阅读。下载所有笔记、从 GitHub 仓库搬，以及图片怎么处理。
- [Markdown 转 PDF](https://marsdawn.southern-light.dev/zh-hans/markdown-to-pdf/index.md): 免费的 Markdown 转 PDF 工具：在 Mac 上用 marsdawn 命令行，一个命令就把 Markdown 转成 PDF，表格、数学公式、Mermaid 图表和代码高亮都在。
- [MarsDawn 对比：VS Code 预览、Obsidian、QLMarkdown、LynxOffice](https://marsdawn.southern-light.dev/zh-hans/vs/index.md): 写给正在挑选工具、要在 Mac 上读 Markdown（常常是代理写的）的人。下表每一格都出自厂商自己的页面或我们实际的检查，日期都是 2026 年 10 月 16 日（MarsDawn 的 PDF 格子更新于 2026 年 11 月 7 日）；产品会变，格子也可能过时。发现错误，请写信到支持页上的地址。
- [MacMD Viewer 对比 MarsDawn](https://marsdawn.southern-light.dev/zh-hans/vs/macmd-viewer/index.md): MacMD Viewer 是只读的 Markdown 查看器，USD 19.99。MarsDawn 边编辑边预览，免费试用 14 天，之后 USD 4.99 解锁一次。逐项比较，附来源。
- [2026 Mac Markdown 查看器推荐](https://marsdawn.southern-light.dev/zh-hans/best-markdown-viewer-mac/index.md): 比较 8 款 Mac Markdown 查看器的价格、Mermaid、数学公式、PDF、自动重新载入、快速查看与原生／Electron，并说明各自适合谁。
- [命令行工具](https://marsdawn.southern-light.dev/zh-hans/cli/index.md): 免费的 marsdawn 命令行工具：在 Mac 上从终端、脚本或 LLM 代理把 Markdown 导出成 PDF，并提供 JSON 输出。用 Homebrew 安装。
- [给 AI 代理的 marsdawn 参考](https://marsdawn.southern-light.dev/zh-hans/cli/agents/index.md): 给调用 marsdawn 把 Markdown 转成 PDF 的 AI 代理与脚本的参考：命令、JSON 输出、Schema、退出代码与系统需求。
- [给代理的 skill](https://marsdawn.southern-light.dev/zh-hans/cli/skill/index.md): 一个文件，让写程序的代理把自己写的 Markdown 在 MarsDawn 里打开给你审阅，也学会安装 marsdawn、把 Markdown 导出成 PDF，并读懂 JSON 结果。
- [MCP 服务器](https://marsdawn.southern-light.dev/zh-hans/cli/mcp/index.md): marsdawn 没有自己的 AI 模型，是哪个代理写出 Markdown 都无所谓。可以从 CLI、skill 文件，或 marsdawn-mcp 这个 MCP 服务器调用，三者最后都运行同一个 export。
- [节省 token 的审阅方式](https://marsdawn.southern-light.dev/zh-hans/token-efficient-review/index.md): 人在 MarsDawn 里读排版后的页面，不会被读回代理的 context。工具调用本身返回的也只是精简的 JSON，不是排版内容，调用本身就很便宜。
- [在别处看 Markdown，对比 MarsDawn](https://marsdawn.southern-light.dev/zh-hans/vs/markdown-preview-tools/index.md): MarsDawn 对比在 VS Code 内置预览、浏览器扩展，或 Claude Desktop 文件预览里看 Markdown：各自能排版出什么，打开一个文件要花多少功夫。
- [主题](https://marsdawn.southern-light.dev/zh-hans/themes/index.md): 内置四种预览主题，各有浅色与深色；在 Mac 版 MarsDawn 的设置里打开主题图库，还能安装更多。快速查看也会用你选的主题。
- [打造一个主题](https://marsdawn.southern-light.dev/zh-hans/themes/new/index.md): 挑选颜色和几个样式选项，实时看它们套用在范例文档上，再把主题送出成一个 GitHub issue。不用安装，也不用 git。
- [和代理一起做主题](https://marsdawn.southern-light.dev/zh-hans/themes/agents/index.md): 给 AI 代理的 MarsDawn 主题制作参考：theme.json 每个字段的类型与范围、检查并渲染的 CLI 流程、交给人的链接，以及怎么投稿。
- [主题图库](https://marsdawn.southern-light.dev/zh-hans/themes/gallery/index.md): 浏览 MarsDawn 的预览主题，每一个都经过开发者审核；可以按场景筛选，也可以举报有问题的主题。在浏览器里打造自己的主题，不用安装，也不用 git。
- [分享导出的 PDF](https://marsdawn.southern-light.dev/zh-hans/sharing-exported-pdfs/index.md): 把代理写的 Markdown 导出成 PDF，交给不写 Markdown、也不会安装任何东西的同事。不用懂语法，不用装 app，也不需要账号就能打开。
- [为什么 AI 写的东西还是需要人读过](https://marsdawn.southern-light.dev/zh-hans/reviewing-ai-output/index.md): AI 写的 Markdown 还是得由人来理解，不能因为读起来通顺就直接相信。MarsDawn 把排版后的页面和源代码并排，也把 Mermaid 图表与 KaTeX 数学式画出来，让结构一眼就看得懂。
- [读懂代理交回来的 Markdown](https://marsdawn.southern-light.dev/zh-hans/reading-agent-output/index.md): AI 代理把工作成果交成 Markdown：计划、规格、进度报告。做代理的人怎么谈检查点和失败、这些产出为什么难读，以及五分钟审完一份计划的检查清单。
- [代理的透明](https://marsdawn.southern-light.dev/zh-hans/agent-transparency/index.md): Anthropic 谈打造代理的指南要求透明：把规划步骤摊开来。它说了什么、没说什么，以及为什么这些步骤最后多半变成一份要有人读的 Markdown。
- [审代理计划](https://marsdawn.southern-light.dev/zh-hans/reviewing-agent-plans/index.md): 代理交出计划、还没开始执行之前，用六个步骤、大约五分钟把它审完。什么编辑器都能用，附一份实际的例子。
- [AI 一天交出一堆 .md，先读哪几份](https://marsdawn.southern-light.dev/zh-hans/too-many-markdown-files/index.md): 代理一天丢来一堆 .md，读不完？按顺序来：先看等你回答的，再看会改代码或数据的，然后是说做完的。附 30 秒分流法和交件格式。
- [用 AI 代理接手旧项目](https://marsdawn.southern-light.dev/zh-hans/understand-legacy-codebase/index.md): 让代理改旧项目之前，先叫它写一份 Markdown 导览和 Mermaid 流程图。附可直接复制的提示词、范例导览，以及怎么抓出猜的和写错的地方。
- [代理设计模式](https://marsdawn.southern-light.dev/zh-hans/agent-design-patterns/index.md): Andrew Ng 提出的四种代理设计模式：reflection、tool use、planning、multi-agent collaboration，以及每一种通常会交回什么要你读的文件。
- [我们怎么测试](https://marsdawn.southern-light.dev/zh-hans/how-we-test/index.md): 同一个测试，在一台 Mac 上通过，在另一台上失败。产品没坏，是测试读到了屏幕的色彩。我们怎么一层一层地测试，以及你也能照做的四个习惯。
- [更新记录](https://marsdawn.southern-light.dev/zh-hans/changelog/index.md): MarsDawn App 与免费的 marsdawn 命令行工具，每个版本改了什么。
- [路线图](https://marsdawn.southern-light.dev/zh-hans/roadmap/index.md): MarsDawn 在 Mac、iPhone 与 iPad 上正在做和接下来要做的功能，按版本列出。不写日期，未排期的项目另行标明。
- [编者的阅读笔记](https://marsdawn.southern-light.dev/zh-hans/reading-notes/index.md): 六篇短笔记，谈打造 AI 代理的人实际主张了什么——Anthropic、Chip Huyen、Lilian Weng、Harrison Chase、LangChain 与 Andrew Ng——以及这些主张对“要读代理交回来的东西”的人分别意味着什么。
- [阅读笔记：Anthropic](https://marsdawn.southern-light.dev/zh-hans/reading-notes/anthropic-building-effective-agents/index.md): Anthropic 在 2024 年 12 月发表的指南把 workflow 和代理分开来看，并描述了五种 workflow 模式，其中一种让另一次 LLM 调用来审查。这对落进你文件夹的东西来说，意味着什么。
- [阅读笔记：Chip Huyen](https://marsdawn.southern-light.dev/zh-hans/reading-notes/chip-huyen-agents/index.md): Chip Huyen 在 2025 年 1 月的文章里，把代理的动作分成 read-only 和 write action 两种。这个分法为什么是核准计划前，快速抓出该多看一眼的那一行的好方法。
- [阅读笔记：Lilian Weng](https://marsdawn.southern-light.dev/zh-hans/reading-notes/lilian-weng-llm-agents/index.md): Lilian Weng 2023 年被广泛引用的整理，把 LLM 代理描述成大脑加上规划、记忆、工具使用。每个部件通常会留给你读什么，以及她点名的一个限制：计划遇到意外不太会调整。
- [阅读笔记：Harrison Chase](https://marsdawn.southern-light.dev/zh-hans/reading-notes/harrison-chase-what-is-an-agent/index.md): Harrison Chase 2024 年对代理的定义，以及他自己的 agentic 光谱；他主张系统愈往自主那端走，就愈需要可观测性——从读那份文件的人的角度重新看一遍。
- [阅读笔记：LangChain（Jess Ou）](https://marsdawn.southern-light.dev/zh-hans/reading-notes/langchain-what-is-an-agent/index.md): LangChain 2026 年由 Jess Ou 撰写的《What is an AI agent?》，定义几乎和 Harrison Chase 2024 年那篇一样，并描述了一套自动评测代理的流程。这套流程哪里还留给人，哪里不留。
- [阅读笔记：Andrew Ng](https://marsdawn.southern-light.dev/zh-hans/reading-notes/andrew-ng-design-patterns/index.md): 在 The Batch 的五篇文章里，Andrew Ng 依可靠与可预测的程度，帮 reflection、tool use、planning 和 multi-agent collaboration 排序——这个排序，对你该多仔细检查哪一种的产出，有什么提示。
- [模板](https://marsdawn.southern-light.dev/zh-hans/templates/index.md): 给代理写、你来读的文档用的 Markdown 模板：规格文档、流程图和会议记录，每份都附一段给代理的提示词。
- [规格文档模板](https://marsdawn.southern-light.dev/zh-hans/templates/spec/index.md): Markdown 规格文档模板，包含需求、Mermaid 流程图和验收标准。代理来填，你在 MarsDawn 里审阅。
- [流程图模板](https://marsdawn.southern-light.dev/zh-hans/templates/flowchart/index.md): Markdown 的 Mermaid 流程图模板，图的下方把步骤写出来。在 Mac 上预览，也能导出成 PDF。
- [会议记录模板](https://marsdawn.southern-light.dev/zh-hans/templates/meeting-notes/index.md): Markdown 会议记录模板，列出决议和行动项，每项都有负责人。代理来写，你在 MarsDawn 里确认。
- [English](https://marsdawn.southern-light.dev/privacy/index.md): MarsDawn collects no data by default. Optional usage statistics stay off until you consent, and your documents and settings stay on your devices.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/privacy/index.md): MarsDawn 預設不收集任何資料。選用的使用統計在同意前保持關閉，你的文件與設定都留在你的裝置上。
- [日本語](https://marsdawn.southern-light.dev/ja/privacy/index.md): MarsDawn はデフォルトでデータを収集しません。オプションの利用統計は同意するまでオフのままで、文書と設定はあなたのデバイス上に残ります。
- [Deutsch](https://marsdawn.southern-light.dev/de/privacy/index.md): MarsDawn erhebt standardmäßig keine Daten. Optionale Nutzungsstatistiken bleiben deaktiviert, bis du zustimmst, und deine Dokumente und Einstellungen bleiben auf deinen Geräten.
- [Français](https://marsdawn.southern-light.dev/fr/privacy/index.md): MarsDawn ne collecte aucune donnée par défaut. Les statistiques d’utilisation facultatives restent désactivées tant que vous n’y consentez pas, et vos documents et vos réglages restent sur vos appareils.
- [Español](https://marsdawn.southern-light.dev/es/privacy/index.md): MarsDawn no recopila datos por omisión. Las estadísticas de uso opcionales permanecen desactivadas hasta que des tu consentimiento, y tus documentos y tus ajustes se quedan en tus dispositivos.
- [한국어](https://marsdawn.southern-light.dev/ko/privacy/index.md): MarsDawn은 기본적으로 데이터를 수집하지 않습니다. 선택적 사용 통계는 동의하기 전까지 꺼져 있으며, 문서와 설정은 사용자의 기기에 남습니다.
