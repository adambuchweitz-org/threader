"""Launch the staged app with no display and check what the package carries."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

app = Path(sys.argv[1]).resolve()
notices, share = {
    "win32": (app.parent / "Licenses", app.parent / "share"),
    "darwin": (app.parent.parent / "Resources" / "Licenses", app.parent.parent / "Resources"),
}.get(sys.platform, (app.parent.parent / "share" / "doc" / "threader",
                     app.parent.parent / "share" / "threader"))
for name in ("README.md", "LICENSE", "Geist.txt", "Lucide.txt", "Blood.txt",
             "Blood-third-party.md", "Unicode.txt", "wgpu-native-MIT.txt",
             "wgpu-native-Apache-2.0.txt"):
    if not (notices / name).stat().st_size:
        raise SystemExit(f"Empty notice: {name}")
# The app falls back to system fonts and no logo when these are missing, so a
# package without them would still launch.
for name in ("threader.svg", "fonts/Geist-Regular.ttf", "fonts/Geist-Medium.ttf",
             "fonts/Geist-SemiBold.ttf", "fonts/Geist-Bold.ttf",
             "fonts/GeistMono-Regular.ttf", "fonts/GeistMono-Medium.ttf"):
    if not (share / name).stat().st_size:
        raise SystemExit(f"Empty resource: {name}")

env = os.environ.copy()
for key in ("LD_LIBRARY_PATH", "DYLD_LIBRARY_PATH", "DYLD_FRAMEWORK_PATH", "THREADER_SHARE"):
    env.pop(key, None)
with tempfile.TemporaryDirectory() as tmp:
    shot = Path(tmp) / "window.png"
    env.update(OMARCHY_LOOK_SCREENSHOT=str(shot), THREADER_SCREENSHOTS=tmp)
    subprocess.run([app], env=env, cwd=tmp, timeout=60, check=True)
    if not shot.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("The packaged app did not render a PNG")
