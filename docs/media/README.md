# README media

The English, Simplified Chinese, and Japanese banners, animated hover demonstrations, and feature showcases are rendered from the shipped extension's JavaScript and CSS. Each language gets its own interface, captions, and sample work metadata.

All artwork and work details are synthetic, all-ages examples. No live lookups or real work covers are used. Prices are illustrative. The documentation harness stubs browser extension APIs and retains a reference to the closed shadow root for screenshots and verification; the shipped extension is unmodified by the renderer.

To regenerate (Python 3.11+):

```sh
pip install playwright pillow
python -m playwright install chromium
python docs/media/render.py
```

The renderer also verifies that the card's copy action copies the expected work URL. Output is stored in `docs/assets/`. The build scripts exclude these documentation files from extension packages.
