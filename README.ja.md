<p align="center"><a href="README.md" lang="en">English</a> · <a href="README.zh-CN.md" lang="zh-CN">简体中文</a> · <strong>日本語</strong></p>

<p align="center"><img src="docs/assets/dlook-lite-banner-ja.png" alt="DLook Lite — 作品番号にカーソルを合わせるだけ" width="100%" /></p>

<h1 align="center">DLook Lite</h1>

<p align="center"><strong>作品番号にカーソルを合わせるだけ。</strong></p>
<p align="center">ほかのサイトを見ながら、DLsite作品の情報と価格を確認してシェア。</p>

<p align="center">
  <a href="https://github.com/CbShuiMu/DLook-Lite/releases/latest"><img src="https://img.shields.io/github/v/release/CbShuiMu/DLook-Lite?style=flat-square&amp;color=2563eb" alt="最新リリース" /></a>
  <img src="https://img.shields.io/badge/ブラウザ-Chrome%20%7C%20Edge%20%7C%20Firefox-2563eb?style=flat-square" alt="Chrome・Edge・Firefox" />
  <img src="https://img.shields.io/badge/表示言語-5-eab308?style=flat-square" alt="5言語対応" />
</p>

<p align="center"><a href="https://github.com/CbShuiMu/DLook-Lite/releases/latest"><strong>ダウンロード</strong></a> · <a href="https://dlook.site/extensions?product=lite">製品紹介</a> · <a href="https://github.com/CbShuiMu/DLook-Lite/issues">不具合・ご要望</a> · <a href="https://github.com/CbShuiMu/DLook">DLook</a></p>

---

## 気になる作品を、その場で確認

掲示板や記事、おすすめリストでDLsiteの作品番号を見かけたら、カーソルを合わせてみてください。カバー、タイトル、サークル、制作者、販売日、評価、販売数、現在価格、割引率、DLookの記録最安値など、収録済みの情報がカードに表示されます。

DLook Liteは、`RJ`・`BJ`・`VJ`に6～10桁の数字が続く作品番号と、DLsiteの商品リンクを認識します。DLsiteとDLook以外のサイトで動作します。DLsite内で最安値カードを表示するには、[DLook本体の拡張機能](https://github.com/CbShuiMu/DLook)をご利用ください。

## 操作デモ

<p align="center"><img src="docs/assets/dlook-lite-demo-ja.gif" alt="日本語の操作デモ：作品番号にカーソルを合わせ、プレビューを開いてリンクをコピー。" width="100%" /></p>

デモは拡張機能の実際の画面を使用しています。作品は架空の全年齢向けサンプルで、価格は表示例です。実際のセール情報ではありません。

## DLook Liteでできること

| 機能 | できること |
| --- | --- |
| **ページを移動せずプレビュー** | テキストの作品番号やDLsiteの商品リンクにカーソルを合わせ、収録済みの情報を確認できます。 |
| **価格を比較** | 現在価格、割引率、セール終了日時、記録最安値を表示。「最安値更新」「最安」「記録最安値」を区別します。 |
| **ほかの言語版を探す** | カードから収録済みの関連言語版を開けます。言語名は各言語の表記で表示します。 |
| **価格推移を確認** | 価格推移ボタンからDLookの作品ページへ移動できます。 |
| **作品をシェア** | リンクをコピーしたり、カバー・価格情報・QRコード入りの画像を作成できます。 |
| **利用するサイトを選択** | 全体のオン・オフと、現在のサイトだけのオン・オフを切り替えられます。 |
| **表示言語を選択** | ブラウザに合わせるほか、中文・English・日本語・한국어・ไทยを選択できます。 |

<p align="center"><img src="docs/assets/dlook-lite-showcase-ja.png" alt="日本語の機能紹介：実際のプレビュー、3種類の価格表示、設定、シェア画像。" width="100%" /></p>

紹介画像の作品情報と価格はサンプルです。実際の検索では、作品タイトルと制作者名は元の表記を維持します。

## 3ステップで始める

1. **下記の手順でインストール**し、ご利用のブラウザに追加します。
2. **ほかのサイトを開き**、DLsiteの商品リンクや`RJ12345678`のような作品番号を探します。
3. **リンクや番号にカーソルを合わせ**、作品を確認します。カードからDLsiteを開く、価格推移を見る、リンクをコピーする、画像をシェアすることができます。

拡張機能のアイコンをクリックすると、全体と現在のサイトのスイッチ、表示言語、更新確認を利用できます。ブラウザ内部のページや拡張機能が許可されていないページでは動作しません。

## インストール

[GitHub Releases](https://github.com/CbShuiMu/DLook-Lite/releases/latest)からダウンロードしてください。

| ファイル | 用途 |
| --- | --- |
| `dlook-lite-0.2.8.zip` | Chrome / Edgeの手動インストール用。拡張機能のフォルダーを1つ含みます。 |
| `dlook-lite-chrome-store-0.2.8.zip` | Chrome Web Store提出用。`manifest.json`はZIPの直下にあります。 |
| `dlook-lite-edge-0.2.8.zip` | Edge Add-ons提出用。`manifest.json`はZIPの直下にあります。 |
| `dlook-lite-firefox-0.2.8.zip` | 未署名のFirefox拡張機能。 |
| `dlook-lite-firefox-0.2.8-source.zip` | Firefox審査用ソースと、外部依存のないビルドスクリプト。 |
| `SHA256SUMS.txt` | 5つのZIPファイルのSHA-256チェックサム。 |

### ChromeとEdge

Chrome / Edge 116以降が必要です。`dlook-lite-0.2.8.zip`を固定の場所に展開し、`chrome://extensions`または`edge://extensions`を開きます。**デベロッパーモード**を有効にし、**パッケージ化されていない拡張機能を読み込む**から、`manifest.json`を含む内側のフォルダーを選択してください。

### Firefox

パッケージはデスクトップ版Firefox 140以降とAndroid版Firefox 142以降を対象としています。ReleaseのZIPは**未署名**のため、通常のインストールにはMozillaによる署名が必要です。デスクトップでの開発用には、FirefoxのZIPを展開し、`about:debugging#/runtime/this-firefox`で**一時的なアドオンを読み込む**を選び、`manifest.json`を指定します。Firefoxの再起動時に削除されます。ソースZIPは審査・再ビルド用で、直接インストールできません。

### 更新

このリポジトリのReleaseを1日1回確認し、新しいバージョンがあるとアイコンに`NEW`を表示します。手動で読み込んだ場合は、新しいZIPをダウンロードして元のインストール先のファイルを置き換え、ブラウザの拡張機能管理ページで再読み込みしてください。

## データとプライバシー

- 作品情報は[DLook](https://dlook.site)から取得します。認識した作品番号を`dlook.site/api/lookup`へ送信しますが、閲覧ページのURLやページ全体の内容は送信しません。この通信にはCookieとリファラーを含めません。
- 更新確認にはGitHub APIを使用します。シェア画像の作成時にはDLookまたはDLsiteの画像ホストからカバーを取得し、画像とQRコードをローカルで生成します。
- 記録最安値は、**DLookが収集した適用済みの価格記録の範囲内**の最安値です。DLsiteの全履歴を示すものではありません。価格、割引、終了日時、販売状況は変わるため、購入前にDLsiteでご確認ください。
- DLookから返される商品リンクにはアフィリエイト用のパラメーターが含まれる場合があります。クリックすると、そのリンクを通じて公式作品ページを開きます。
- DLook LiteはDLsiteと提携関係にありません。作品名、カバー、商標などの権利は各権利者に帰属します。

[プライバシーポリシー](https://dlook.site/privacy) · [利用規約](https://dlook.site/terms)

## 開発

JavaScript・CSS・HTMLをそのまま使用し、フロントエンドのバンドル処理は不要です。Python 3.11以降の標準ライブラリで各ブラウザ用のZIPを作成し、Node.js 18以降で既存のコアテストを実行できます。

```sh
node --test tests/*.test.mjs
python scripts/pack_quick_preview.py
```

出力先は`exports/quick-preview-v<バージョン>/`です。更新確認のため、Releaseのタグは`quick-preview-v<バージョン>`を使用します。[quick-preview-extension](quick-preview-extension)に拡張機能のソース、[scripts](scripts)にビルドスクリプト、[docs/media](docs/media)に3言語の紹介画像を再生成するためのファイルがあります。同梱の`vendor/qrcode.js`はqrcode-generator 2.0.4で、MITライセンス表記を保持しています。

## フィードバック

未収録の作品、表示の不具合、ご要望は[Issues](https://github.com/CbShuiMu/DLook-Lite/issues)へお寄せください。作品番号、ブラウザのバージョン、再現手順があると助かります。アカウントや決済の個人情報は記載しないでください。

役に立ったら、このリポジトリへの**Star**や、必要としている方への紹介をお願いします。
