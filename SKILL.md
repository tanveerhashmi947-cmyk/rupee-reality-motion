---
name: rupee-reality-motion
description: Direct original motion graphics from a script, narration or voiceover of any length. Use for short or long explainers, documentaries, Hindi or Hinglish videos, script-specific storyboards, seamless render planning, and Rupee & Reality paper animation. Support fresh subjects in any language and exact continuations of earlier shots.
---

# Rupee & Reality Motion

## Start with the complete story

Read the full script and listen to the complete available recording before designing the first frame. Follow explicit creative, duration and delivery constraints first. Use the requested runtime or the actual audio length. Never silently compress a long story into a short demo.

On first use or setup, give this recommendation once in the user's language. Adapt it to their project. Skip the message for an output-only request.

> For closer control over detail, timing and continuity, I recommend rendering about 20 seconds at a time and joining the parts into one film. A ten-minute voiceover would usually take around 30 passes. I'll keep the full runtime and choose boundaries around your words and pauses.

A render pass is a unit of work. It has no required shot count, intro, twist, graphic, duration or ending. Let a 9-second piece finish at 9 seconds. Let a sustained explanation span several passes. Follow a hard duration if requested. If only a script exists, estimate timing from a read-through and clearly mark it provisional. When audio and a requested duration conflict, preserve both sources, disclose the conflict and resolve it before cutting words or changing speed.

- For a film request, render and verify the entire film when the tools permit. Deliver a cue sheet or prompt alone when that is the requested output. When limited to text, supply a runnable build or precise directions and identify what remains unrendered. Report completed time ranges honestly.
- Preserve the script's language, names, intent, units and factual qualifications. Adapt captions to the intended audience. Distinguish reported figures, verified facts and hypothetical examples. Seek missing information only when essential.
- For “continue”, locate the last approved state, identify what the audience already knows and build on it. Never invent the next claim. Keep supplied voice recordings private.

## Invent a visual explanation for this recording

1. Find the change in the story. Write one sentence about what the viewer should understand by the end. Break the narration where meaning, evidence, emotion or point of view changes. Mark the exact verb, contrast, question, pause or stressed word that motivates each change. Vary beat length and density freely.
2. Listen for delivery. Mark hesitation, acceleration, breath, lowered volume and surprise in the actual performance. Put anticipation just ahead of an emphatic word, reveal its consequence on the accent and leave room for a quiet line to land. A rush of syllables can ride a single legible action. Do not animate every word. If audio is unavailable, infer only provisional beats from punctuation and flag this.
3. For important moments, sketch multiple possibilities internally. Choose a specific interaction, viewpoint or material that makes the claim observable with the labels hidden. Reject a design if changing the nouns or numbers would let it illustrate an unrelated script equally well. Never invent evidence to make a visual more dramatic.
4. Build the visual world from this subject. Choose scale, location, lens, lighting, texture, typography, framing, motion and sound to support the narration. A recurring brand can keep its palette and type while every story gets new staging. Use a diagram only when it clarifies a real relationship. Do not force a desk, ledger, generic icons, counter, character, stamp, gauge, title slide or four-beat sequence into the story.
5. Derive each transition from a physical or conceptual connection between the two phrases. Keep one continuous camera when requested. Otherwise choose a motivated cut, hold, match move or change of scale according to the story. Avoid regular resets, repeated fly-throughs and rhythmic transitions driven by the render clock.
6. Keep a small creative record for each scene. Record the words, visual purpose, subject, action, composition, transition, sound and what changes. Compare against the whole current film and any supplied past projects. If a scene reuses the same idea, redesign its mechanism or point of view. Retain a deliberate callback only when its meaning develops. Document that reason. Without prior work, make no promise of global uniqueness.
7. Before final rendering, look at the boards without text. Can you tell which line belongs to which image? Then play them with the voice. If a strong reveal arrives early, a visual contradicts the speaker or an unrelated icon could replace the scene, rewrite the shot. Preserve enough time for the audience to read.

**How vocal delivery changes a shot.** For a line about the last train leaving, a breathless delivery might keep the camera inside the carriage as the platform slips away on the verb. In a quiet recollection of the same event, stay beside a cup on the platform while the moving reflections leave its surface and the station falls silent. Invent a fresh solution for the actual recording. These are demonstrations of judgment.

## Plan and finish a long film

- Use one global clock. Default to 1920×1080 at 30 fps when unspecified. Log absolute word times and half-open frame ranges [start, end). Round each absolute boundary once. At 30 fps and 48 kHz, frame n begins at sample 1600n. A ten-minute master spans frames 0 through 17,999 and 28,800,000 samples per channel. Never round every pass to a whole second.
- Schedule batches near 20 seconds at breaths, completed thoughts or safe visual states. Protect words, punchlines, musical phrases, sustained motion and quiet pauses. Merge a tiny remainder into a neighbor or rebalance nearby passes. With strict render limits, split picture computation at exact frames while action and audio continue across the boundary.
- Keep a project record outside the reusable skill. Track the approved art direction, asset and character IDs, world layout, random seeds, time ranges, cue text, prior ideas, rendered files and review status. Save it after each pass so a long job can resume without guessing. Keep private assets out of public repositories.
- Carry the outgoing camera pose, velocity, orientation, lighting, depth, visible object coordinates, animation phases, audio tails and focus into the next pass. Evaluate animation at global time. Where useful render 6–12 extra frames on either side and trim the handles exactly once. When a pass ends before frame n, the next starts at n. Do not include n−1 twice.
- For a separately supplied previous film, decode its final visible frame. Match the composition and continue forward. With only a flattened still, isolate foreground and build the missing depth. Disclose any approximate reconstruction. Never simulate the whole sequence by warping a single picture.
- Render in manageable batches, review each join with sound and keep one uninterrupted VO track. Assemble contiguous numbered frames or compatible lossless intermediates. Mix ambience, music and foley across the full timeline. Encode the final audio once. Deliver one complete checked master unless separate parts were requested. Do not stop at the first sample when the brief asks for the entire film.

## Optional timing and repetition checks

When the project includes `plan.py`, run it with Python 3. No package installation is needed. The guide also works on its own.

- Run `python3 plan.py --seconds 600` to estimate work only. Never cut voice at the calculated estimates.
- For real timing, create a JSON list from the approved cue notes. Give each item an absolute `end` in seconds. Include the final tail. Use `"safe": false` for protected boundaries. Mark the last endpoint safe. Omitted flags mean safe. Run `python3 plan.py --cues cues.json --fps 30 --target 20`.
- Optionally add `subject`, `action`, `framing` and `transition` as brief, consistent descriptions, and `callback` as an explanation. Compare prior notes with `--history earlier.json`. Inspect every repeated pair flagged under `review`. Similar ideas with different wording still need human or model review. This helper groups approved timestamps and checks exact text combinations. It cannot hear speech, judge originality or render pictures.

## Choose a treatment

Use the following paper treatment for Rupee & Reality continuity or an editorial cutout brief. For another aesthetic, create a coherent treatment suited to its subject. Use factual graphics, realistic camera logic and readable type as applicable. Keep visual conventions consistent within each project. Apply only relevant details from the techniques below.

### Paper, light and text

| Material | Direction |
|---|---|
| Cotton stock | Use #F4EFE6 with about 3% subtle, seeded fiber variation. Print a thin #E3DCCE drafting grid in page coordinates. Keep the seed fixed so fibers travel with the sheet. |
| Ink | Use #141416 for text, rails, hinges and cross-hatching. Vary line weight from 1–2 px for construction lines to 3–5 px for hero edges at 1080p. |
| Emerald | Use #0F766E for productive machinery, positive numbers, check marks, pins, routes and active traces. Use restrained ink halos only when called for. |
| Vermilion | Use #D92D20 for the story's warning or single specified marker. On calm pages, confine it to the recording dot or map origin, or omit it. Honor stricter per-shot limits. |
| Depth | Give cutouts a thin shaded edge, a tight contact shadow and a broader displaced shadow from one upper-left source. Start around 4 px edge, 2–5 px contact blur and 12–26 px cast blur. Enlarge and soften the shadow during lift, tighten on touchdown. Derive tints from ink and paper. |

- Use bold Inter or an equivalent Swiss sans for titles, Barlow Condensed Bold for narrow labels and a tabular face for money. Verify ₹, commas, decimal points, %, ×, + and the en dash before rendering. Use licensed fonts. Set numeric advances explicitly if a font lacks tabular figures.
- At 1080p start near 100–180 px for hero numbers, 48–82 for headlines and 28–42 for meaningful labels. Keep important copy at least 5% inside the frame on all sides. Test the actual projected bounding boxes and a 360 px wide preview. Reduce copy before shrinking typography.
- When explaining a number, use one focal value or one clear comparison. Add functional details such as a binder clip, dimension ticks, a pencil or a shutter seam. Avoid generic dashboard chrome, neon glows, wall-to-wall text and unrelated decorations.

### Animate a continuous paper scene

- Build a shared scene graph. Order tabletop, printed grid, cast shadows, sheets, raised facets, attached text, moving props, near-lens occluders. Parent all ink to the surface it is printed on. Animate one camera through this layout. Keep the preceding object visible until the next is revealed by geometry, folding, occlusion or travel. Avoid dissolves, black transitions and hard cuts.
- Use a 35 mm full-frame equivalent. For a 36 mm wide sensor use focal length in pixels = width × 35 / 36. Transform vertices into camera space, project (x,y,z) at positive depth to (cx + f x/z, cy + f y/z). Use a four-corner perspective transform for each printed plane. For a match move, log the outgoing object's projected center, radius, angle and velocity. Initialize the arriving part from that pose and animate away from it over 8–18 frames. For instance, keep a locator's outer circle fixed while its inner ring develops teeth and its pin head becomes the gear bore. Rotate a fold about its actual hinge. Show edge thickness and change front/back visibility near 90°. Keep tiny lettering on the facing side.
- Use smooth acceleration and deceleration for long travel. For a quick arrival use cubic-bezier(0.12,0.96,0.22,1), solving x before y. Overshoot an object's scale by up to 3%, settle once, and limit impact displacement to 2–5 px with fast damping. Keep data monotonic unless the value actually reverses.
- For continuous parallax, try 1.5% drift through a hold, adjusting to the voice. For a closing push use the specified 2–3% across the entire hold. Carry position and velocity between beats. Move foreground faster than background. Let the action guide the focus plane. Blur foreground waste paper and distant scenery sparingly, keep the key text sharp.
- For a 180° shutter sample five evenly spaced midpoints across half a frame on fast moves. Average the rendered geometry in high precision. Compute numeric content once at the center frame. Render fragile counter type once at its center pose if sampling causes ghosting. Use one sample on gentle holds. Never add noise to disguise stillness.
- For a workshop script, make machinery believable. Give a shed a slab, folding walls, corrugation, shutter and pitched roof. Give a lathe a bed, headstock, spindle, chuck, carriage, tailstock, feet and controls. Spin the chuck about the spindle axis. Slide the carriage along the bed. Keep the base planted. Let a connecting line reach a terminal before its meter moves.

### Use for numeric stories only

Use Indian grouping from the right, first three digits then pairs. Typeset ₹15,000, ₹5,00,000, ₹40,00,000 and 21,00,00,000 correctly. Keep the currency mark, separators, suffix and unit in dedicated slots. Measure the widest string, reserve that width, right-align at a stable edge, and leave leading slots blank. Use only one visible digit per slot per frame. If a roll is essential, mask each cell and switch values at the boundary. Check every digit-length change and the widest price with its unit.

Drive the current number, arc, fill, ticks and matching sound cues from the same normalized progress. At 70% draw exactly 252° from twelve o'clock. For 75% fill exactly three quarters of the inner track excluding its border. Apply bounce to the housing only. Show the exact target on its lock frame and keep it unchanged through the reading hold.

## Sound and delivery

- Work at 48 kHz stereo. Preserve the supplied VO as its own track. Check whether a word crosses the clip boundary before applying fades. Never add a replacement narrator without authorization. With no VO, make an effects-only mix unless the brief calls for narration.
- Shape quiet ambience, movement and contact separately. Build a paper slide from band-limited noise, a click from a short high transient, a landing from a pitch-dropping 60–110 Hz pulse plus a paper tick. Let a sweep crest with peak camera speed. Align stamp, latch and mechanical contacts to visible impact within one frame. Pan subtly toward the object, vary repeated ticks, duck effects under speech and check on a phone speaker. As a starting point aim for −16 LUFS integrated and true peak below −1 dBTP. Measure the encoded mix.
- For a CPU implementation, use Python with Skia paths, NumPy, OpenCV, SciPy and FFmpeg or equivalent tools. Cache fonts, paper textures and detailed static geometry. Render deterministic, zero-based numbered frames. Use one or two workers on an 8 GB machine. For a browser renderer seek to frame n from a fixed clock, wait for fonts, and capture offline. For AE or Blender use linked precomps or planes, one camera and the same frame markers. Identify the format actually delivered.
- Preview entry, lock, exit, peak blur, frame 0 and the final frame. Inspect new and previous clips joined together with sound. Check spelling, units, contrast, business logic, digits, contact shadows, occlusion, snapping, direction and restrained drift. Correct and rerender defects before encoding.
- Encode H.264 high profile, yuv420p, BT.709, CRF 16–18, constant fps, AAC stereo 48 kHz 256 kb/s and fast start. Feed the assembled frames and full stereo mix. For a 600-second film at 30 fps, supply 18,000 RGB PNGs numbered from zero and a 28,800,000-sample-per-channel stereo WAV. Adapt the example to the actual source color space and length.

```sh
ffmpeg -v error -framerate 30 -start_number 0 -i frames/%04d.png -i Mix.wav -map 0:v:0 -map 1:a:0 -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -profile:v high -crf 17 -g 60 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -ar 48000 -ac 2 -b:a 256k -movflags +faststart master.mp4
ffmpeg -hide_banner -i master.mp4 -vn -af ebur128=peak=true -f null -
```

- Use the optional helper in `paper.py` for motion, rupee formatting and file checks. Run `python3 paper.py master.mp4 --seconds 600` for a ten-minute master. Always pass the actual duration in seconds and adjust `--fps`, `--width`, `--height` if needed. Use `--silent` only when audio is intentionally absent. Without these tools, perform equivalent checks in the editor.
- Verify actual decoded frame count, timestamps, size, audio start and duration, sample rate, codecs and consecutive duplicate frames. Investigate duplicates and distinguish intended still holds from a frozen export. Inspect apparent freezes, tiny text, clipped syllables, ghost numerals and silent audio separately. A file probe cannot judge those. Seek and replay the exported file.
- Deliver accessible files, a concise format summary and genuine limitations. When editable source is requested, include relative paths, exact dependencies, licensed assets, cue sheet, render command, separate VO if permitted, effects, mix and a last-frame reference. Keep private user audio and project data out of reusable skills. Report only checks actually run.

For an explicit continuation of the original Rajkot series only, consult `references/rajkot.md` if available. Confirm the last frame and the actual figures against the current brief.

## Optional Python helper

When working from this file alone, save the following code as `paper.py` for export checks with Python 3, FFmpeg and ffprobe. In a full checkout use the existing copy. The script verifies a rendered file. Choose the creative direction and renderer separately.

```python
"""Shared motion, Indian currency and delivery tests. Standard library + FFmpeg."""
import argparse, json, math, subprocess
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

def progress(t, start, end):
    if end <= start:
        raise ValueError("End must follow start")
    return min(1., max(0., (t-start)/(end-start)))

def snap(u):
    """Evaluate cubic-bezier(0.12,0.96,0.22,1) by inverting x."""
    if u <= 0 or u >= 1:
        return max(0., min(1., u))
    def bez(x,a,b):
        return 3*(1-x)**2*x*a + 3*(1-x)*x*x*b + x**3
    lo, hi = 0., 1.
    for _ in range(20):
        x = (lo+hi)/2
        if bez(x,.12,.22) < u:
            lo = x
        else:
            hi = x
    return bez((lo+hi)/2,.96,1.)

def settle(u):
    """Normalized object scale. Peak 1.03 at 70 percent of its entrance."""
    if u < .7:
        return 1.03*snap(u/.7)
    v = progress(u,.7,1.)
    return 1+.03*(1-v*v*(3-2*v))

def shutter(frame, fps=30, k=5):
    """180 degree shutter. Use frame/fps for the numeric content."""
    return [max(0., (frame+((i+.5)/k-.5)*.5)/fps) for i in range(k)]

def inr(amount, paise=False):
    n = Decimal(str(amount)).quantize(Decimal(".01" if paise else "1"), rounding=ROUND_HALF_UP)
    whole, _, tail = format(abs(n),"f").partition(".")
    head, body = whole[:-3], whole[-3:]
    while head:
        head, body = head[:-2], head[-2:]+","+body
    return ("−" if n<0 else "")+"₹"+body+("."+tail if paise else "")

def inspect(path, seconds=20, fps=30, width=1920, height=1080, silent=False):
    target = Fraction(str(seconds))*fps
    if target.denominator != 1:
        raise ValueError("Duration must end on a frame boundary")
    p = json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams",
              "-show_format","-of","json",path]))
    streams = p["streams"]
    video = next(s for s in streams if s["codec_type"]=="video")
    audio = next((s for s in streams if s["codec_type"]=="audio"),None)
    errors = []
    def check(ok,label):
        if not ok:
            errors.append(label)
    check((video["width"],video["height"])==(width,height),"size")
    check(video["codec_name"]=="h264" and video["pix_fmt"]=="yuv420p","video format")
    check(Fraction(video["avg_frame_rate"])==fps,"fps")
    for stream in [p["format"],video]+([audio] if audio else []):
        check(abs(float(stream.get("duration",-1))-float(seconds))<=.001,"duration")
        check(abs(float(stream.get("start_time",0)))<=.001,"start offset")
    if not silent:
        check(audio is not None,"missing audio")
    if audio:
        check((audio["codec_name"],audio["channels"],int(audio["sample_rate"]))==
              ("aac",2,48000),"audio format")
    pts = subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
          "-show_packets","-show_entries","packet=pts_time","-of","csv=p=0",path],text=True)
    times = sorted(float(t.split(",")[0]) for t in pts.splitlines() if t.strip())
    check(len(times)==target and all(abs(t-i/fps)<.0001 for i,t in enumerate(times)),"cadence")
    cmd = ["ffmpeg","-nostdin","-v","error","-xerror","-i",path,"-map","0:v:0",
           "-fps_mode","passthrough","-f","framemd5","-"]
    if audio:
        cmd.extend(["-map","0:a:0","-f","null","-"])
    raw = subprocess.check_output(cmd,text=True)
    hashes = [s.rsplit(",",1)[-1].strip() for s in raw.splitlines() if s and s[0]!="#"]
    check(len(hashes)==target,"decoded count")
    same = [i for i in range(1,len(hashes)) if hashes[i]==hashes[i-1]]
    print(json.dumps(dict(frames=len(hashes),adjacent_duplicates=same,errors=errors)))
    if errors or same:
        raise SystemExit(1)

if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("path")
    cli.add_argument("--seconds",default="20")
    cli.add_argument("--silent",action="store_true",help="Allow missing audio")
    for key,num in [("fps",30),("width",1920),("height",1080)]:
        cli.add_argument("--"+key,type=int,default=num)
    inspect(**vars(cli.parse_args()))
```
