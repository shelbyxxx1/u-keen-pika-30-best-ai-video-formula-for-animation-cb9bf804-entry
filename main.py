import os
from pathlib import Path


FORMULA = (
    "1 Krita: milo.png=front/side/back sheet; small orange tabby, big green eyes, "
    "blue knitted scarf; fixed markings/proportions.\n"
    "2 ComfyUI/AnimateDiff-Evolved: DreamShaper8/SD1.5,mm_sd_v15_v2,seed314159,"
    "Euler,24steps,CFG6,motion scale0.6,context16/overlap4; "
    "IPAdapter Plus(milo.png,0.8) EVERY scene;576x1024,24fps,96frames.\n"
    '3 Render per scene, T="{action}; Milo as sheet; Pixar-style 3D; '
    'soft warm lighting; locked camera"; neg="flicker,morph,text". '
    "Next first frame=prior last; img2img denoise0.35; retain seed/ref.\n"
    "S1: T{Milo walks alone in gentle rain, finds an unlit paper lantern}.\n"
    "S2: T{lantern lights warm gold; rain turns to sparkles}.\n"
    "S3: T{Milo shares lantern light with friends under one big umbrella}.\n"
    "4 Piper en_US-lessac-medium=Milo only; friends silent. "
    'VO S1:"Oh?" S2:"Warm!" S3:"Come close." -16LUFS. '
    "Foley layers: S1 rain/paper,S2 chimes,S3 rain -26dBFS; "
    "same 72BPM felt-piano loop -30dBFS.\n"
    "5 FFmpeg: Lanczos1080x1920,9:16,24fps; mix -14LUFS/-1dBTP; "
    "H.264 CRF18/AAC48kHz/192kbps."
)


def clear_directory(directory: Path) -> None:
    for stale in sorted(directory.iterdir(), key=lambda path: path.name):
        if stale.is_symlink() or not stale.is_dir():
            stale.unlink()
        else:
            clear_directory(stale)
            stale.rmdir()


def main() -> None:
    if not 900 <= len(FORMULA) <= 1000:
        raise ValueError("Formula must contain 900 to 1000 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_directory(output_dir)
    (output_dir / "entry.txt").write_text(FORMULA, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
