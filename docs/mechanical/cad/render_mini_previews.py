"""Render OpenSCAD Manifold preview PNGs for RTK_Rover_Mini CAD v1.2.0.

Discovers openscad.com dynamically (no hardcoded user paths) and renders 5
high-resolution PNG views into docs/mechanical/cad/previews/ with
--backend=Manifold --hardwarnings --render.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

__filename__ = os.path.basename(__file__)
__version__ = "v1.2.0"

CAD_DIR = Path(__file__).resolve().parent
SCAD_PATH = CAD_DIR / "rtk_rover_mini_enclosure.scad"
PREVIEW_DIR = CAD_DIR / "previews"


def find_openscad() -> str:
    """Locate openscad.com console wrapper without hardcoding user directories."""
    on_path = shutil.which("openscad.com")
    if on_path:
        return on_path
    candidates = [
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "OpenSCAD (Nightly)" / "openscad.com",
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "OpenSCAD" / "openscad.com",
    ]
    local_appdata = os.environ.get("LOCALAPPDATA")
    if local_appdata:
        candidates.append(Path(local_appdata) / "Programs" / "OpenSCAD" / "openscad.com")
    for c in candidates:
        if c.is_file():
            return str(c)
    raise FileNotFoundError("openscad.com not found on PATH or standard install locations.")


def render_view(openscad_bin: str, out_name: str, part: str, camera: str,
                defines: list[str] | None = None, imgsize: str = "1600,1200") -> None:
    out_path = PREVIEW_DIR / out_name
    cmd = [
        openscad_bin,
        "--backend=Manifold",
        "--hardwarnings",
        "--render",
        "--projection=p",
        "--colorscheme=Tomorrow",
        f"--imgsize={imgsize}",
        f"--camera={camera}",
        "-D", f'PART="{part}"',
    ]
    if defines:
        for d in defines:
            cmd.extend(["-D", d])
    cmd.extend(["-o", str(out_path), str(SCAD_PATH)])

    print(f"  Rendering {out_name} (PART={part})...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr, file=sys.stderr)
        raise RuntimeError(f"OpenSCAD render failed for {out_name} (rc={res.returncode})")
    if res.stderr.strip():
        print(f"    stderr: {res.stderr.strip()}")
    size_kb = out_path.stat().st_size / 1024.0
    print(f"    [OK] {out_name} ({size_kb:.1f} KB)")


def main() -> None:
    print(f"=== {__filename__} {__version__} ===")
    openscad_bin = find_openscad()
    print(f"Using OpenSCAD: {openscad_bin}")
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)

    views = [
        (
            "cad_preview_exploded.png",
            "all",
            "0,42,-8,62,0,38,500",
            ['COVER_OPT="pole"', "SHOW_HARDWARE=true", "EXPLODE_MM=26"],
        ),
        (
            "cad_preview_bench_open.png",
            "bench_open",
            "0,42,8,48,0,18,400",
            ["SHOW_HARDWARE=true"],
        ),
        (
            "cad_preview_front_right.png",
            "all",
            "0,42,-20,58,0,52,200",
            ['COVER_OPT="flat"', "SHOW_HARDWARE=true", "EXPLODE_MM=0"],
        ),
        (
            "cad_preview_rear_covers.png",
            "rear_covers_compare",
            "30,42,4,48,0,16,520",
            [],
        ),
        (
            "cad_preview_print_plates.png",
            "print_plates",
            "16,-6,10,46,0,10,640",
            [],
        ),
    ]
    for out_name, part, camera, defines in views:
        render_view(openscad_bin, out_name, part, camera, defines)

    print(f"\n=== ALL {len(views)} PREVIEWS RENDERED CLEANLY ===")


if __name__ == "__main__":
    main()
