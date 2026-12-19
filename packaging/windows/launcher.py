"""Windows webview shell for the Inkframe UI."""
import sys
from pathlib import Path
import webview


def main():
    bundle_root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    page = bundle_root / "dist" / "index.html"
    if not page.is_file():
        raise FileNotFoundError(f"Inkframe interface not found: {page}")
    webview.create_window(
        "Inkframe Studio",
        page.as_uri(),
        width=1440,
        height=940,
        min_size=(1100, 700),
        background_color="#101114",
    )
    webview.start(gui="edgechromium", debug=False)


if __name__ == "__main__":
    main()
