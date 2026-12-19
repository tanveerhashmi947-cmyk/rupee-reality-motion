# Rupee & Reality Motion

A reusable production skill for continuous, paper-cutout finance explainers. It takes a script or voiceover through shot continuity, cue sheets, Indian currency graphics, foley, and export checks.

**Made for Rupee & Reality · Packaged by Vibe Grid**

## Quickstart

Attach [SKILL.md](SKILL.md) to a chat with your AI assistant, then give it your topic, script or voiceover, exact on-screen copy, duration, and aspect ratio. For a continuation, include the last approved frame or the previous clip. The defaults are 1920×1080, 30 fps, and 20 seconds.

> Use the attached skill. Make a 12-second paper-cutout finance explainer about a sample ₹1,25,000 sale. Show costs without calling the remaining amount profit. Use one continuous camera move. Deliver a cue sheet and, if you can render, a checked MP4.

The skill works as a standalone brief. It does not require a paid plugin or an account. Rendering depends on the tools available to your assistant. No footage, fonts, or voice tracks are bundled.

## Optional MP4 checker

Install Python 3, FFmpeg, and ffprobe. From the repo root, run:

```sh
python3 paper.py master.mp4 --seconds 20 --fps 30 --width 1920 --height 1080
```

Use `python` instead of `python3` if that is how Python is installed on your machine. Add `--silent` only for intentionally silent exports.

[paper.py](paper.py) includes easing, frame sampling, and Indian rupee formatting. The CLI checks H.264/yuv420p, frame size, duration, cadence, and (when present) AAC stereo at 48 kHz. It flags consecutive duplicate video frames for review. It validates an existing export; it does not render one or assess legibility, continuity, or audio quality.

The production examples in the skill are animation references, not independently verified financial claims or advice.
