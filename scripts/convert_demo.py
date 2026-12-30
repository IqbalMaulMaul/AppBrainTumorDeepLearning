"""Optional: pip install imageio-ffmpeg==0.6.0, then python scripts/convert_demo.py."""
import subprocess
from pathlib import Path

import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[1]
folder = ROOT / 'evidence/video'
subprocess.run([
    imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-i', str(folder / 'video_demo.webm'),
    '-c:v', 'libx264', '-crf', '23', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
    str(folder / 'video_demo.mp4'),
], check=True)
