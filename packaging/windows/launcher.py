"""Windows webview shell for the Inkframe UI."""
import ctypes
import sys
from pathlib import Path
import webview

APP_USER_MODEL_ID = "studio.inkframe.app"


def apply_window_icon(window, icon_path):
    """Set the native WinForms caption icon to the same ICO embedded in Inkframe.exe."""
    if sys.platform != "win32":
        return
    try:
        import clr

        clr.AddReference("System.Drawing")
        from System.Drawing import Icon

        window.native.Icon = Icon(str(icon_path))
    except Exception as exc:
        print(f"Could not apply Inkframe window icon: {exc}", file=sys.stderr)


def main():
    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_USER_MODEL_ID)
    bundle_root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    page = bundle_root / "dist" / "index.html"
    icon_path = bundle_root / "assets" / "inkframe.ico"
    if not page.is_file():
        raise FileNotFoundError(f"Inkframe interface not found: {page}")
    window = webview.create_window(
        "Inkframe Studio",
        page.as_uri(),
        width=1440,
        height=940,
        min_size=(1100, 700),
        background_color="#101114",
    )
    if window is not None:
        window.events.shown += lambda: apply_window_icon(window, icon_path)
    webview.start(gui="edgechromium", debug=False)


if __name__ == "__main__":
    main()
