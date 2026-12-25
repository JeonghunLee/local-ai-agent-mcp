import shutil
import subprocess
import sys
from pathlib import Path

ELECTRON_DIR = Path(__file__).resolve().parent
ROOT_DIR = ELECTRON_DIR.parent


def run(command: list[str], cwd: Path) -> None:
    print("$", " ".join(command), flush=True)
    subprocess.run(command, cwd=cwd, check=True)


def main() -> int:
    npm = shutil.which("npm")
    if npm is None:
        print("npm was not found. Install Node.js first.", file=sys.stderr)
        return 1

    try:
        run([sys.executable, "-m", "mkdocs", "build", "--clean", "-d", str(ELECTRON_DIR / "site")], ROOT_DIR)
        run([npm, "install"], ELECTRON_DIR)
        run([npm, "run", "dist"], ELECTRON_DIR)
    except subprocess.CalledProcessError as exc:
        print(f"Failed with exit code {exc.returncode}.", file=sys.stderr)
        return exc.returncode

    print(f"Created in {ELECTRON_DIR / 'dist'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
