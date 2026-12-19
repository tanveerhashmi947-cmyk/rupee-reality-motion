# Rupee & Reality Motion

**One story, one continuous voice track, as many shots as the story needs.**

Use a script or recording in any language to direct original motion graphics. A financial explainer, a quiet documentary and a science short should look and move differently. Keep a channel's identity without repeating its shots.

**Made for Rupee & Reality · Packaged by Vibe Grid**

> **For quality, render about 20 seconds at a time.** A 10-minute film takes roughly 30 passes at that pace. Finish the thought, keep the voice intact and join the passes into one film. The runtime, shot lengths and number of scenes remain flexible. A 24-second sentence can stay together.

## Get started

[Open the standalone skill](SKILL.md) and attach the raw Markdown file to your AI assistant, or copy it into your project's instructions. For an agent with a local skills directory, clone this repository into that directory and select **rupee-reality-motion**. The recommendation above is part of the first-use instructions. Cloning alone runs no code.

```sh
git clone https://github.com/tanveerhashmi947-cmyk/rupee-reality-motion.git
```

Try this with your own voiceover.

> Meri poori recording suno. Har scene uske words, pauses aur emotion se design karo. Pichhle video ki staging repeat mat karna. Quality ke liye natural breaks ke paas roughly 20-second parts mein render karo aur ek final MP4 do.

The skill guides creative decisions. Video output depends on the assistant's rendering tools. No private recordings or paid plugins are included.

## What keeps each film different?

- **Start with the voice.** A breathless train departure could follow the moving platform through a carriage window. In a quiet memory, the same train might only appear as a reflection leaving a teacup.
- **Test the idea.** Hide the labels. If the shot could illustrate another script with a simple text swap, design a more specific action.
- **Remember earlier shots.** Compare subjects, actions, framing and transitions throughout the film and against any earlier notes supplied. Keep a callback when the story gives it a new meaning.
- **Carry motion across the join.** Preserve the camera, focus, lighting, action, sound tails and the global clock. Keep the original VO intact. No compulsory intro, four-beat sequence or outro per pass.

The [Rajkot case study](references/rajkot.md) documents five earlier chapters for continuity. Use it only for a requested reference or sequel.

## Optional tools

Use Python 3.9+ from the repository root. The timing planner needs only the standard library.

```sh
python3 plan.py --seconds 600
python3 plan.py --cues example.json --target 20 --fps 30
python3 plan.py --cues example.json --history example.json
python3 -m unittest -v test_plan
```

The first command estimates 30 passes and 18,000 frames. The second groups the [fictional story about a washed-out path](example.json) into 18.7 s and 22.6 s. The third intentionally compares the example to itself so you can see repetition warnings.

Supply a JSON array with one absolute end time in seconds per cue, including the final tail. Set `"safe": false` to protect an unfinished sentence or action. Other ends are eligible. The planner minimizes squared deviation from the target using only eligible endpoints. Frame and 48 kHz sample ranges exclude the end. A runtime estimate alone cannot identify safe pauses.

Optional fields `subject`, `action`, `framing` and `transition` enable checks for matching pairs. Use `callback` to explain an intentional return. The tool flags normalized text matches for review. It does not transcribe, measure emotional delivery, guarantee originality or create visuals.

## Check the exported film

Install FFmpeg and ffprobe, then pass the actual duration, frame rate and size.

```sh
python3 paper.py master.mp4 --seconds 600 --fps 30 --width 1920 --height 1080
```

[paper.py](paper.py) checks H.264/yuv420p, duration, cadence, decoded frames and AAC stereo at 48 kHz. Add `--silent` only for an intentionally silent film. Inspect reported duplicates, readability and the sound at each join. Use `python` in place of `python3` if needed.
