<p align="center"><strong>English</strong> · <a href="README.zh-CN.md" lang="zh-CN">简体中文</a> · <a href="README.ja.md" lang="ja">日本語</a></p>

<p align="center"><img src="docs/assets/dlook-lite-banner-en.png" alt="DLook Lite — A work ID becomes a preview." width="100%" /></p>

<h1 align="center">DLook Lite</h1>

<p align="center"><strong>A work ID becomes a preview.</strong></p>
<p align="center">Preview DLsite works, check prices, and share discoveries while browsing other websites.</p>

<p align="center">
  <a href="https://github.com/CbShuiMu/DLook-Lite/releases/latest"><img src="https://img.shields.io/github/v/release/CbShuiMu/DLook-Lite?style=flat-square&amp;color=2563eb" alt="Latest release" /></a>
  <img src="https://img.shields.io/badge/Browsers-Chrome%20%7C%20Edge%20%7C%20Firefox-2563eb?style=flat-square" alt="Chrome, Edge and Firefox" />
  <img src="https://img.shields.io/badge/Interface_languages-5-eab308?style=flat-square" alt="5 interface languages" />
</p>

<p align="center"><a href="https://github.com/CbShuiMu/DLook-Lite/releases/latest"><strong>Download</strong></a> · <a href="https://dlook.site/extensions?product=lite">Product page</a> · <a href="https://github.com/CbShuiMu/DLook-Lite/issues">Issues &amp; suggestions</a> · <a href="https://github.com/CbShuiMu/DLook">DLook</a></p>

---

## From a recommendation to the details

Spot a DLsite work ID in a discussion, article, or recommendation list? Hover over it to see a preview with the cover, title, circle, creators, release date, rating, sales, current price, discount, and DLook's recorded low, where available.

DLook Lite recognizes `RJ`, `BJ`, and `VJ` followed by 6–10 digits, as well as DLsite product links. It runs on other websites; DLsite and DLook pages are excluded. For price cards on DLsite itself, use the [main DLook extension](https://github.com/CbShuiMu/DLook).

## See it in action

<p align="center"><img src="docs/assets/dlook-lite-demo-en.gif" alt="English demonstration: hover a work ID, open the preview, and copy its link." width="100%" /></p>

The animation uses the actual extension interface with a fictional, all-ages work and illustrative prices. It is a demonstration, not a live offer.

## What you can do with DLook Lite

| Feature | How it helps |
| --- | --- |
| **Preview without leaving the page** | Hover a plain-text work ID or DLsite product link to see the available work information. |
| **Compare prices** | See the current price, discount, sale end time, and recorded low, with distinct new-low, at-low, and recorded-low states. |
| **Explore related editions** | Open available language editions from the preview. Edition names retain their native language. |
| **Open price history** | Follow the price-history button to the work's page on DLook. |
| **Share a discovery** | Copy the work link or create a share image with the cover, price information, and a QR code. |
| **Choose where it runs** | Use the global switch or disable previews for the current website. |
| **Choose your interface language** | Follow the browser language or select 中文, English, 日本語, 한국어, or ไทย. |

<p align="center"><img src="docs/assets/dlook-lite-showcase-en.png" alt="English feature showcase: actual preview, three price states, settings, and a share image." width="100%" /></p>

All work details and prices in these illustrations are examples. Product names and creator names from real lookups retain their original text.

## Get started in three steps

1. **Install the package for your browser** using the instructions below.
2. **Open another website** containing a DLsite product link or a work ID such as `RJ12345678`.
3. **Hover the link or ID** to preview the work. Use the card to open DLsite, check price history, copy a link, or share an image.

The extension icon opens the global switch, current-site switch, language selector, and update checker. Browser internal pages and pages that do not allow extensions cannot display previews.

## Installation

Download files from [GitHub Releases](https://github.com/CbShuiMu/DLook-Lite/releases/latest).

| File | Purpose |
| --- | --- |
| `dlook-lite-0.2.8.zip` | Chrome / Edge manual installation; contains one top-level extension folder. |
| `dlook-lite-chrome-store-0.2.8.zip` | Chrome Web Store upload package, with `manifest.json` at the archive root. |
| `dlook-lite-edge-0.2.8.zip` | Edge Add-ons upload package, with `manifest.json` at the archive root. |
| `dlook-lite-firefox-0.2.8.zip` | Unsigned Firefox extension package. |
| `dlook-lite-firefox-0.2.8-source.zip` | Firefox reviewer source with a dependency-free build script. |
| `SHA256SUMS.txt` | SHA-256 checksums for all five archives. |

### Chrome and Edge

Requires Chrome / Edge 116 or newer. Extract `dlook-lite-0.2.8.zip` to a permanent location. Open `chrome://extensions` or `edge://extensions`, enable **Developer mode**, click **Load unpacked**, and select the inner folder containing `manifest.json`.

### Firefox

The package targets Firefox 140+ on desktop and Firefox 142+ on Android. Release ZIPs are **unsigned**; normal installation requires a Mozilla-signed add-on. For desktop development, extract the Firefox ZIP, open `about:debugging#/runtime/this-firefox`, choose **Load Temporary Add-on**, and select `manifest.json`. Temporary add-ons are removed when Firefox restarts. The source ZIP is for review and rebuilding, not direct installation.

### Updates

The extension checks this repository's releases once a day and shows a `NEW` badge when a newer version is available. For a manually loaded extension, download the new ZIP, replace the files in the original installation folder, and reload the extension from the browser's extensions page.

## Data and privacy

- Work data comes from [DLook](https://dlook.site). The extension sends recognized work IDs to `dlook.site/api/lookup`; it does not send the visited page URL or full page content, and these requests omit cookies and referrers.
- GitHub's API is contacted for update checks. Sharing an image fetches its cover from DLook or DLsite image hosts; the share image and QR code are generated locally.
- A recorded low means the lowest effective price **among records collected by DLook**, not the complete DLsite price history. Availability, discounts, and sale end times can change; confirm details on DLsite before purchasing.
- Product links returned by DLook may contain affiliate parameters. Clicking them opens the official work through the supplied link.
- DLook Lite is independent of DLsite. Work titles, covers, and trademarks belong to their respective owners.

[Privacy policy](https://dlook.site/privacy) · [Terms of service](https://dlook.site/terms)

## Development

The extension uses readable JavaScript, CSS, and HTML with no bundling step. Python 3.11+ builds the browser packages using only the standard library. Node.js 18+ runs the existing core tests.

```sh
node --test tests/*.test.mjs
python scripts/pack_quick_preview.py
```

Packages are written to `exports/quick-preview-v<version>/`. Release tags use `quick-preview-v<version>` so the update checker can find them. See [quick-preview-extension](quick-preview-extension) for extension source, [scripts](scripts) for packaging, and [docs/media](docs/media) for reproducible localized illustrations. The bundled `vendor/qrcode.js` is qrcode-generator 2.0.4 and retains its MIT notice.

## Feedback and support

Report missing works, preview issues, or suggestions in [Issues](https://github.com/CbShuiMu/DLook-Lite/issues). Include the work ID, browser version, and reproduction steps. Leave out private account and payment information.

If DLook Lite helps you browse, consider giving this repository a **Star** or sharing it with someone who would find it useful.
