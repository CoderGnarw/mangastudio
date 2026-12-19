"""Build the Windows app executable and wrap it in an Inno Setup installer."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    if sys.platform != "win32":
        raise SystemExit("The Windows installer must be built on Windows.")
    subprocess.run([sys.executable, str(ROOT / "assets" / "render_icon.py")], cwd=ROOT, check=True)
    icon = ROOT / "assets" / "inkframe.ico"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "PyInstaller",
            "--noconfirm",
            "--clean",
            "--windowed",
            "--name",
            "Inkframe",
            "--icon",
            str(icon),
            "--add-data",
            f"{ROOT / 'dist'};dist",
            "--add-data",
            f"{icon};assets",
            str(ROOT / "packaging" / "windows" / "launcher.py"),
        ],
        cwd=ROOT,
        check=True,
    )
    bundled_python = ROOT / "dist" / "Inkframe" / "_internal" / f"python{sys.version_info.major}{sys.version_info.minor}.dll"
    if not bundled_python.is_file():
        raise SystemExit(f"PyInstaller output is incomplete, missing {bundled_python}")
    iscc = shutil.which("ISCC.exe") or shutil.which("ISCC")
    if not iscc:
        candidates = [
            Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"))
            / "Inno Setup 6"
            / "ISCC.exe",
            Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
            / "Inno Setup 6"
            / "ISCC.exe",
        ]
        iscc = next((str(path) for path in candidates if path.is_file()), None)
    if not iscc:
        raise SystemExit("Inno Setup 6 is required. Install it, then rerun this command.")
    subprocess.run(
        [iscc, "/Q", str(ROOT / "packaging" / "windows" / "inkframe.iss")],
        cwd=ROOT,
        check=True,
    )
    installer = ROOT / "release" / "Inkframe-Setup.exe"
    if not installer.is_file():
        raise SystemExit(f"Expected installer output was not created: {installer}")
    print(f"Installer created: {installer}")


if __name__ == "__main__":
    main()
