import argparse
import subprocess
from pathlib import Path

EPISODES = [
    ("01", "#1b2838", 120.0),
    ("02", "#2b2118", 146.8),
    ("03", "#2b1612", 196.0),
    ("04", "#1b1d26", 220.0),
    ("05", "#14161f", 261.6),
    ("06", "#0f2430", 293.7),
    ("07", "#23221b", 174.5),
    ("08", "#181b24", 246.7),
    ("09", "#261f14", 164.5),
    ("10", "#1b2420", 130.8),
]

def run(cmd):
    subprocess.run(cmd, check=True)

def build_procedural_short(code, bg, freq, out_mp4: Path, duration: int = 12):
    vf = "vignette=PI/4,eq=contrast=1.08:brightness=0.02,format=yuv420p"
    af = (
        f"sine=frequency={freq}:duration={duration},"
        f"lowpass=f=900,volume=0.08,loudnorm=I=-16:TP=-1.5:LRA=11"
    )
    run([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", f"color=c={bg}:s=1080x1920:d={duration}:r=24",
        "-f", "lavfi", "-i", af,
        "-vf", vf,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
        "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart",
        str(out_mp4),
    ])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ep", help="Ex.: 03 (se omitido, gera todos)")
    parser.add_argument("--duration", type=int, default=12)
    args = parser.parse_args()

    videos_dir = Path("videos")
    videos_dir.mkdir(exist_ok=True)
    targets = [e for e in EPISODES if not args.ep or e[0] == args.ep.zfill(2)]
    for code, bg, freq in targets:
        out_mp4 = videos_dir / f"ep-{code}.mp4"
        build_procedural_short(code, bg, freq, out_mp4, duration=args.duration)
        print(f"OK: {out_mp4}")

if __name__ == "__main__":
    main()
