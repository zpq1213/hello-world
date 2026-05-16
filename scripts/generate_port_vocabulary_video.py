#!/usr/bin/env python3
"""Generate a short vocabulary lesson video for the English word "port"."""

from __future__ import annotations

import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "assets"
VIDEO_DIR = ROOT / "videos"
ASS_PATH = ASSET_DIR / "port-vocabulary.ass"
NARRATION_PATH = ASSET_DIR / "port-narration.txt"
OUTPUT_PATH = VIDEO_DIR / "port-vocabulary-lesson.mp4"
FONT_DIR = "/usr/share/fonts/truetype/noto"
DURATION_SECONDS = 66


NARRATION = """Welcome! Today we will learn the English word port.
Port is pronounced port. It has several useful meanings.
First, a port is a harbor, a place where ships arrive and leave.
Example: The ship arrived at the port in the morning.
Second, in technology, a port is a connection point for data.
Example: HTTPS usually uses port four four three.
Third, as a verb, to port software means to adapt it for another system.
Example: The team ported the app to Android.
You can remember the word family with the idea of carrying.
Transport means carry across. Import means carry in. Export means carry out.
Portable means easy to carry.
Quick quiz: Which sentence uses port as a verb?
The answer is: They ported the app to Android.
Great job. Keep practicing the word port."""


ASS = r"""[Script Info]
Title: Port Vocabulary Lesson
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Noto Sans,76,&H00FFFFFF,&H000000FF,&H00162A4A,&H80203048,1,0,0,0,100,100,0,0,1,3,1,5,60,60,30,1
Style: Subtitle,Noto Sans,40,&H00BFE6FF,&H000000FF,&H00162A4A,&H80203048,0,0,0,0,100,100,0,0,1,2,1,5,70,70,30,1
Style: Body,Noto Sans,42,&H00FFFFFF,&H000000FF,&H00162A4A,&H80203048,0,0,0,0,100,100,0,0,1,2,1,5,80,80,30,1
Style: Small,Noto Sans,31,&H00D8E7FF,&H000000FF,&H00162A4A,&H80203048,0,0,0,0,100,100,0,0,1,2,1,5,90,90,30,1
Style: Highlight,Noto Sans,46,&H002ADFFF,&H000000FF,&H00162A4A,&H80203048,1,0,0,0,100,100,0,0,1,2,1,5,80,80,30,1
Style: Footer,Noto Sans,25,&H008BA6C8,&H000000FF,&H00162A4A,&H80203048,0,0,0,0,100,100,0,0,1,1,0,2,80,80,35,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:05.50,Title,,0,0,0,,English Vocabulary\N{\c&H2ADFFF&}port{\c&HFFFFFF&}
Dialogue: 0,0:00:00.40,0:00:05.50,Subtitle,,0,0,0,,A quick lesson in meaning, examples, and memory tips
Dialogue: 0,0:00:05.50,0:00:11.00,Title,,0,0,0,,port
Dialogue: 0,0:00:05.50,0:00:11.00,Subtitle,,0,0,0,,Pronunciation: /pɔːrt/ or /pɔːt/\NSay it: port
Dialogue: 0,0:00:11.00,0:00:19.00,Highlight,,0,0,0,,Meaning 1: a harbor
Dialogue: 0,0:00:11.00,0:00:19.00,Body,,0,0,0,,A port is a place where ships arrive and leave.\NExample: The ship arrived at the port in the morning.
Dialogue: 0,0:00:19.00,0:00:27.00,Highlight,,0,0,0,,Meaning 2: a tech connection point
Dialogue: 0,0:00:19.00,0:00:27.00,Body,,0,0,0,,In computing, a port is a numbered place where data connects.\NExample: HTTPS usually uses port 443.
Dialogue: 0,0:00:27.00,0:00:35.00,Highlight,,0,0,0,,Meaning 3: to adapt software
Dialogue: 0,0:00:27.00,0:00:35.00,Body,,0,0,0,,As a verb, to port means to move software to another system.\NExample: The team ported the app to Android.
Dialogue: 0,0:00:35.00,0:00:47.00,Highlight,,0,0,0,,Word family: "carry"
Dialogue: 0,0:00:35.00,0:00:47.00,Body,,0,0,0,,transport = carry across\Nimport = carry in\Nexport = carry out\Nportable = easy to carry
Dialogue: 0,0:00:47.00,0:00:54.50,Highlight,,0,0,0,,Memory tip
Dialogue: 0,0:00:47.00,0:00:54.50,Body,,0,0,0,,Think: a port is where things are carried in and out.\NShips, data, and software all "move" through a port.
Dialogue: 0,0:00:54.50,0:01:01.00,Highlight,,0,0,0,,Quick quiz
Dialogue: 0,0:00:54.50,0:01:01.00,Body,,0,0,0,,Which sentence uses port as a verb?\NA. The ship entered the port.\NB. They ported the app to Android.
Dialogue: 0,0:01:01.00,0:01:06.00,Title,,0,0,0,,Answer: B
Dialogue: 0,0:01:01.00,0:01:06.00,Subtitle,,0,0,0,,They ported the app to Android.\NGreat job!
Dialogue: 0,0:00:00.00,0:01:06.00,Footer,,0,0,0,,Vocabulary focus: port
"""


def write_assets() -> None:
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    VIDEO_DIR.mkdir(parents=True, exist_ok=True)
    NARRATION_PATH.write_text(NARRATION, encoding="utf-8")
    ASS_PATH.write_text(ASS, encoding="utf-8")


def build_video() -> None:
    subtitle_filter = (
        "drawbox=x=0:y=0:w=1280:h=720:color=0x111827@0.10:t=fill,"
        f"subtitles={ASS_PATH}:fontsdir={FONT_DIR},"
        "format=yuv420p"
    )
    command = [
        "ffmpeg",
        "-y",
        "-f",
        "lavfi",
        "-i",
        f"color=c=0x0B1020:s=1280x720:r=30:d={DURATION_SECONDS}",
        "-f",
        "lavfi",
        "-i",
        f"flite=textfile={NARRATION_PATH}:voice=slt",
        "-vf",
        subtitle_filter,
        "-filter:a",
        f"apad,atrim=duration={DURATION_SECONDS},loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "18",
        "-c:a",
        "aac",
        "-b:a",
        "128k",
        "-movflags",
        "+faststart",
        "-shortest",
        str(OUTPUT_PATH),
    ]
    subprocess.run(command, check=True)


def main() -> None:
    write_assets()
    build_video()
    print(f"Generated {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
