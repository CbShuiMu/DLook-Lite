<p align="center"><a href="README.md" lang="en">English</a> · <strong>简体中文</strong> · <a href="README.ja.md" lang="ja">日本語</a></p>

<p align="center"><img src="docs/assets/dlook-lite-banner-zh-CN.png" alt="DLook Lite — 悬停作品编号，信息即刻呈现" width="100%" /></p>

<h1 align="center">DLook Lite</h1>

<p align="center"><strong>悬停作品编号，信息即刻呈现。</strong></p>
<p align="center">浏览其他网页时，快速预览 DLsite 作品、查看价格并分享发现。</p>

<p align="center">
  <a href="https://github.com/CbShuiMu/DLook-Lite/releases/latest"><img src="https://img.shields.io/github/v/release/CbShuiMu/DLook-Lite?style=flat-square&amp;color=2563eb" alt="最新版本" /></a>
  <img src="https://img.shields.io/badge/浏览器-Chrome%20%7C%20Edge%20%7C%20Firefox-2563eb?style=flat-square" alt="Chrome、Edge 与 Firefox" />
  <img src="https://img.shields.io/badge/界面语言-5_种-eab308?style=flat-square" alt="5 种界面语言" />
</p>

<p align="center"><a href="https://github.com/CbShuiMu/DLook-Lite/releases/latest"><strong>下载插件</strong></a> · <a href="https://dlook.site/extensions?product=lite">产品介绍</a> · <a href="https://github.com/CbShuiMu/DLook-Lite/issues">问题与建议</a> · <a href="https://github.com/CbShuiMu/DLook">DLook</a></p>

---

## 从看到推荐，到了解作品

在讨论区、文章或推荐列表里看到 DLsite 作品编号？把鼠标停在编号上，即可查看作品卡片：封面、标题、社团、制作人员、发售日期、评分、销量、现价、折扣及 DLook 记录的历史低价；具体字段取决于收录情况。

DLook Lite 识别 `RJ`、`BJ`、`VJ` 加 6～10 位数字的作品编号，以及 DLsite 商品链接。插件在其他网站运行，DLsite 和 DLook 站内不启用。DLsite 站内的史低卡片请使用 [DLook 主扩展](https://github.com/CbShuiMu/DLook)。

## 看看实际操作

<p align="center"><img src="docs/assets/dlook-lite-demo-zh-CN.gif" alt="中文操作演示：悬停作品编号，打开预览卡片并复制链接。" width="100%" /></p>

动图使用插件实际界面，作品为虚构的全年龄示例，价格仅作演示，不代表实时优惠。

## 你可以用 DLook Lite 做什么

| 功能 | 带来的便利 |
| --- | --- |
| **留在当前页面预览** | 悬停纯文本作品编号或 DLsite 商品链接，直接查看已收录的作品信息。 |
| **比较价格** | 查看现价、折扣、优惠截止时间与记录低价，通过新史低、史低、记录低价三种状态理解价格。 |
| **寻找语言版本** | 从卡片打开已收录的其他语言版本；语言名称使用该语言本身的写法。 |
| **查看价格走势** | 点击价格走势，进入 DLook 的对应作品页。 |
| **分享发现** | 复制作品链接，或生成带封面、价格信息与二维码的分享图片。 |
| **选择启用范围** | 使用总开关，也可单独关闭当前网站的预览。 |
| **切换界面语言** | 跟随浏览器，或手动选择中文、English、日本語、한국어、ไทย。 |

<p align="center"><img src="docs/assets/dlook-lite-showcase-zh-CN.png" alt="中文功能展示：实际预览卡片、三种价格状态、设置与分享图片。" width="100%" /></p>

展示图中的作品信息与价格均为示例。实际查询时，作品标题与创作者名称保留来源原文。

## 三步开始

1. **按下方说明安装**适合浏览器的插件包。
2. **打开其他网页**，找到 DLsite 商品链接，或类似 `RJ12345678` 的作品编号。
3. **将鼠标停在链接或编号上**，查看作品；从卡片前往 DLsite、查看价格走势、复制链接或分享图片。

点击插件图标，可调整总开关、当前网站开关、显示语言及检查更新。浏览器内部页面和禁止插件运行的页面无法显示预览。

## 安装

从 [GitHub Releases](https://github.com/CbShuiMu/DLook-Lite/releases/latest) 下载。

| 文件 | 用途 |
| --- | --- |
| `dlook-lite-0.2.8.zip` | Chrome / Edge 手动安装包，内含一个插件目录。 |
| `dlook-lite-chrome-store-0.2.8.zip` | Chrome 应用商店上传包，`manifest.json` 位于压缩包根目录。 |
| `dlook-lite-edge-0.2.8.zip` | Edge 扩展商店上传包，`manifest.json` 位于压缩包根目录。 |
| `dlook-lite-firefox-0.2.8.zip` | 未签名的 Firefox 插件包。 |
| `dlook-lite-firefox-0.2.8-source.zip` | Firefox 审核源码与无需第三方依赖的构建脚本。 |
| `SHA256SUMS.txt` | 五个压缩包的 SHA-256 校验值。 |

### Chrome 与 Edge

需要 Chrome / Edge 116 或更新版本。将 `dlook-lite-0.2.8.zip` 解压至固定位置，打开 `chrome://extensions` 或 `edge://extensions`，开启**开发者模式**，点击**加载已解压的扩展程序**，选择包含 `manifest.json` 的内层目录。

### Firefox

插件包适配桌面 Firefox 140+ 与 Android Firefox 142+。Release 中的 ZIP **未经签名**，日常安装需要经过 Mozilla 签名的插件。桌面开发测试时，可解压 Firefox 包，打开 `about:debugging#/runtime/this-firefox`，点击**临时载入附加组件**并选择 `manifest.json`；重启 Firefox 后临时插件会被移除。源码包用于审核与重新构建，不能直接安装。

### 更新

插件每天检查一次本仓库的 Release，发现新版本时图标显示 `NEW`。手动加载的插件需要下载新 ZIP，将文件覆盖到原安装目录，再到浏览器扩展管理页重新加载。

## 数据与隐私

- 作品数据来自 [DLook](https://dlook.site)。插件将识别到的作品编号发送至 `dlook.site/api/lookup`，不发送当前网页地址或完整页面内容，查询请求不携带 Cookie 和来源页面信息。
- 检查更新时访问 GitHub API。生成分享图片时从 DLook 或 DLsite 图片域名获取封面；分享图片和二维码在本地生成。
- 历史低价指 **DLook 已收录且已生效的价格记录范围内**的最低价，不能代表 DLsite 完整历史。售价、折扣、截止时间和在售状态可能变化，购买前请以 DLsite 官方页面为准。
- DLook 返回的商品链接可能带有推广参数，点击后通过该链接打开官方作品页。
- DLook Lite 与 DLsite 无隶属关系。作品标题、封面、商标等权利归各自权利人所有。

[隐私政策](https://dlook.site/privacy) · [服务条款](https://dlook.site/terms)

## 开发

插件使用可读的 JavaScript、CSS 和 HTML，无需打包前端代码。浏览器安装包使用 Python 3.11+ 标准库构建，已有核心测试使用 Node.js 18+ 运行。

```sh
node --test tests/*.test.mjs
python scripts/pack_quick_preview.py
```

产物位于 `exports/quick-preview-v<版本号>/`。Release 标签必须使用 `quick-preview-v<版本号>`，以便插件检查更新。插件源码见 [quick-preview-extension](quick-preview-extension)，打包脚本见 [scripts](scripts)，三语图片的可复现生成材料见 [docs/media](docs/media)。内置 `vendor/qrcode.js` 为 qrcode-generator 2.0.4，保留 MIT 许可声明。

## 反馈与支持

作品未收录、卡片显示异常或有功能建议？欢迎在 [Issues](https://github.com/CbShuiMu/DLook-Lite/issues) 反馈，并附上作品编号、浏览器版本和复现步骤，请勿提交账号与支付等私人信息。

如果 DLook Lite 让浏览更方便，欢迎 **Star** 本仓库，或分享给同样需要的人。
