---
name: rupee-reality-motion
description: Create or continue Rupee & Reality style finance and manufacturing explainers with one continuous 2.5D paper-cutout camera, Indian currency counters, industrial miniatures, Hindi or Hinglish voiceover and synced foley. Use for Rajkot, GALAT, HIDDEN HISAB, APNI UNIT, PAPER MATH, editorial ledger animation, or a request to match this series from new narration or a previous shot.
---

# Rupee & Reality Motion

## Single-file edition for any AI assistant

Use this document as the production brief when attached to a chat, pasted into project instructions or loaded by a skill-aware assistant. Read the current request and the supplied media first. No previous chat, account, paid plugin or personal file is required to understand these directions. Adapt the implementation to the tools available. Treat the code at the end as optional.

**Quick start in Hinglish**

> Attached guide follow karo. Topic [topic] hai. Meri VO aur agar diya hai toh previous clip ka last frame use karo. [duration] seconds, [aspect ratio]. Exact screen text [copy]. Ek continuous camera move mein finished MP4 banao, sound effects mix karo aur playback check karo. Agar render available nahi hai toh runnable source aur exact export steps do.

**Production handoff for another model**

When a second system must animate the work, fill in this plain-text cue record once per action. Carry final geometry into the next record and include the voice timing. Supply the common style block only once.

```text
Shot length / FPS / size / audio rate =
Beat [first frame, exclusive end) / exact lock =
VO phrase / word time / supplied or verified value =
Inherited object / position / radius / angle / velocity =
Object parts / pivots / occlusion / shadows =
Camera start → camera end / focus / shutter =
Exact type / fixed-width numeric field / unit / read time =
Sound / contact frame / sample / level under VO =
Outgoing object / projected pose / next transition =
Visual test / audio test / repair needed =
```

For text-to-video generation, send the physical actions and camera path as one shot when supported. If the engine imposes clip limits, pass a clean endpoint and matching velocity between clips, verify the seam and describe a stitched result accurately. Keep precise graphics in the compositor. If a previous video is unavailable, use the described exit pose and state the limitation.

Direct the viewer's eye through a single physical paper world. Show a financial idea by making a familiar object change function. Turn a receipt into a chart, a pin into a gear, a sketch into a gate, or two power leads into a spending meter. Change the metaphor to fit each story.

## Decide what to deliver

- Follow the current brief first. If asked to make a video, render, inspect and deliver a playable MP4 when execution is available. For a prompt, plan or source-only request, deliver that requested form. Never pass off a prompt, stills or unexecuted code as a render.
- With text-only tools, write a self-contained build script or production instructions with exact timecodes, layer order, camera poses, text, effects and export settings. State what remains unrendered. With a generative video tool, generate clean text-free artwork or movement and composite the exact text, counters, graphs and narration deterministically. If precise control is unavailable, flag the limitation.
- Read the supplied script, audio, visual references and last shot. For “next” or “continue”, identify the latest approved endpoint. Reuse available assets. Ask only for an indispensable missing fact or file. Never invent a subsequent cost, percentage or voice recording.
- Default to 1920×1080, 16:9, 30 fps constant, 20.000 s. Use English display copy, Hindi or Hinglish VO if supplied, and the user's language for delivery. For another format, recompose the action and adapt all timing. Do not crop out the labels.
- Separate verified facts, user-provided claims and illustrative values. Keep dates, units and denominators intact. Distinguish dispatch, revenue, apparent profit, cash, capex and monthly rent. Never use the figures in the examples as generic financial advice. Label schematic geography and illustrative bills in production notes.

## Build the timeline before drawing

1. Listen to the narration. Log word onsets, pauses and phrases crossing the edit. Keep original speed and start sample. If the user specifies exact animation cues, honor them and disclose any important mismatch with speech. Otherwise let the relevant word drive each reveal, with 2–4 frames of visual anticipation. Keep a number legible through the end of its phrase. Preserve the narrator's phrasing at joins.
2. Work in integer frames. Use half-open intervals. At 30 fps, 20 seconds covers frames 0–599. Frame 600 belongs to the next clip. Round each absolute cue once, without accumulating rounded durations. Mark ranges as [in, out) and lock frames explicitly. Keep any anticipation inside the shot. Sound contact at frame n falls at sample 1600n at 48 kHz.
3. Write a cue sheet with one row per beat. Record start and end frames, spoken phrase, incoming anchor, physical action, outgoing anchor, exact copy, numeric target, camera, sound and lock frame. Reserve about 1–2 s for reading the settled figure. Use fewer objects if the read fails.
4. Without a timed brief, allocate 0–4.5 s to the premise, 4.5–9.5 to evidence, 9.5–14.5 to the change, and 14.5–20 to the outcome. Change the spacing with the narration. Put the action on the page, not in a sequence of title cards.
5. For a continuation, decode the final displayed frame of the previous master. Match frame zero, including perspective, scale, grain and margins. Move immediately from frame one. Prefer prior geometry. With only a flattened still, isolate the foreground, reconstruct the occluded paper behind it, and match the camera before revealing depth. Never stretch one bitmap to fake the whole shot. Without the exact reference, recreate the described anchor and disclose the approximation.

## Lock the visual language

| Material | Direction |
|---|---|
| Cotton stock | Use #F4EFE6 with about 3% subtle, seeded fiber variation. Print a thin #E3DCCE drafting grid in page coordinates. Keep the seed fixed so fibers travel with the sheet. |
| Ink | Use #141416 for text, rails, hinges and cross-hatching. Vary line weight from 1–2 px for construction lines to 3–5 px for hero edges at 1080p. |
| Emerald | Use #0F766E for productive machinery, positive numbers, check marks, pins, routes and active traces. Use restrained ink halos only when called for. |
| Vermilion | Use #D92D20 for the story's warning or single specified marker. On calm pages, confine it to the recording dot or map origin, or omit it. Honor stricter per-shot limits. |
| Depth | Give cutouts a thin shaded edge, a tight contact shadow and a broader displaced shadow from one upper-left source. Start around 4 px edge, 2–5 px contact blur and 12–26 px cast blur. Enlarge and soften the shadow during lift, tighten on touchdown. Derive tints from ink and paper. |

- Use bold Inter or an equivalent Swiss sans for titles, Barlow Condensed Bold for narrow labels and a tabular face for money. Verify ₹, commas, decimal points, %, ×, + and the en dash before rendering. Use licensed fonts. Set numeric advances explicitly if a font lacks tabular figures.
- At 1080p start near 100–180 px for hero numbers, 48–82 for headlines and 28–42 for meaningful labels. Keep important copy at least 5% inside the frame on all sides. Test the actual projected bounding boxes and a 360 px wide preview. Reduce copy before shrinking typography.
- Use one focal number or one clear comparison. Add functional details such as a binder clip, dimension ticks, a pencil or a shutter seam. Avoid generic dashboard chrome, neon glows, wall-to-wall text and unrelated decorations.

## Animate one space

- Build a shared scene graph. Order tabletop, printed grid, cast shadows, sheets, raised facets, attached text, moving props, near-lens occluders. Parent all ink to the surface it is printed on. Animate one camera through this layout. Keep the preceding object visible until the next is revealed by geometry, folding, occlusion or travel. Avoid dissolves, black transitions and hard cuts.
- Use a 35 mm full-frame equivalent. For a 36 mm wide sensor use focal length in pixels = width × 35 / 36. Transform vertices into camera space, project (x,y,z) at positive depth to (cx + f x/z, cy + f y/z). Use a four-corner perspective transform for each printed plane. For a match move, log the outgoing object's projected center, radius, angle and velocity. Initialize the arriving part from that pose and animate away from it over 8–18 frames. For instance, keep a locator's outer circle fixed while its inner ring develops teeth and its pin head becomes the gear bore. Rotate a fold about its actual hinge. Show edge thickness and change front/back visibility near 90°. Keep tiny lettering on the facing side.
- Use smooth acceleration and deceleration for long travel. For a quick arrival use cubic-bezier(0.12,0.96,0.22,1), solving x before y. Overshoot an object's scale by up to 3%, settle once, and limit impact displacement to 2–5 px with fast damping. Keep data monotonic unless the value actually reverses.
- Continue a gentle 1.5% camera drift through holds. For a closing push use the specified 2–3% across the entire hold. Carry position and velocity between beats. Move foreground faster than background. Let the action guide the focus plane. Blur foreground waste paper and distant scenery sparingly, keep the key text sharp.
- For a 180° shutter sample five evenly spaced midpoints across half a frame on fast moves. Average the rendered geometry in high precision. Compute numeric content once at the center frame. Render fragile counter type once at its center pose if sampling causes ghosting. Use one sample on gentle holds. Never add noise to disguise stillness.
- Make machinery believable. Give a shed a slab, folding walls, corrugation, shutter and pitched roof. Give a lathe a bed, headstock, spindle, chuck, carriage, tailstock, feet and controls. Spin the chuck about the spindle axis. Slide the carriage along the bed. Keep the base planted. Let a connecting line reach a terminal before its meter moves.

## Handle amounts and graphs

Use Indian grouping from the right, first three digits then pairs. Typeset ₹15,000, ₹5,00,000, ₹40,00,000 and 21,00,00,000 correctly. Keep the currency mark, separators, suffix and unit in dedicated slots. Measure the widest string, reserve that width, right-align at a stable edge, and leave leading slots blank. Use only one visible digit per slot per frame. If a roll is essential, mask each cell and switch values at the boundary. Check every digit-length change and the widest price with its unit.

Drive the current number, arc, fill, ticks and matching sound cues from the same normalized progress. At 70% draw exactly 252° from twelve o'clock. For 75% fill exactly three quarters of the inner track excluding its border. Apply bounce to the housing only. Show the exact target on its lock frame and keep it unchanged through the reading hold.

## Five reference sequences

Use these as choreography examples. Take all claims and copy for a new subject from that subject's brief. Preserve a prior ending only for an actual continuation.

1. **GALAT, 0–20 s.** Track a truck beside a 600 sq. ft. shed. Lock ₹40,00,000 monthly dispatch at frame 33. Whip toward a rising apparent-profit graph at 120. Reach ₹5,00,000 / MO at 216. Strike GALAT at 246. Gather fragments into a bank card at 300–328, drain to ₹0.00 by 396, flip at 450 and stamp PENDING at 489 on the reverse electricity bill. Treat the ₹3,00,000 bill as a story prop. Use shutter noise, crate thuds, a short gap after impact and a paper snap.
2. **HIDDEN HISAB, 20–40 s.** Start on the bill. Tear the sheet diagonally into a China factory silhouette and Gujarat map. At local 4.50 s turn the Rajkot reticle into a toothed gear. Lock 21,00,00,000 AUTO PARTS / YEAR at 8.00. Pull back at 9.50 into two rows of five sheds. Flip five distinct sheds and close locks at months 6, 9, 12, 15 and 18. Set 50% SHUT DOWN by 13.80. At 14.50 pass through the dark chuck opening into the ledger. Draw a vermilion rule and stamp HIDDEN HISAB. Pair each impact with its own contact sound.
3. **Workshop, 40–60 s.** Lift the ledger into a schematic street map. Land SHAPAR-VERAVAL and AJI GIDC at local 1.38 and 2.94 s. Set 08:00 AM // RAJKOT. Climb at 5.00, slash a wireframe tower at 6.80 and 7.02. Let scraps uncover an unfolding 30 FT × 20 FT blueprint at 10.00. Land the lathe at 12.40. Bring in two operators at 16.05 and 16.75. Finish on their status rings and 02 OPERATORS // SHIFT 01.
4. **APNI UNIT, 60–80 s.** Follow the left operator ring into a 70% dial at local 3.64 s. Preserve the metric's precise scope from the approved narration. Flatten the ring at 5.00. Land 2.5 LAKH+ MSMEs and ₹1,430 CR EXPORTS at 5.88 and 6.24. Draw three illustrative routes from Rajkot at 6.85–8.55. Pull back to the owner's desk at 10.50. Enter a gate drawing at 15.50, open the gates at 16.52, and stamp APNI UNIT at 17.20.
5. **PAPER MATH, 80–100 s.** Pass through the gate. Slide a tilted ledger under a binder clip and stamp PAPER MATH with ON-PAPER SETUP ESTIMATE. At local 4.50 s fold up a 600–800 SQ. FT. shed and swing in ₹15,000 / MO RENT on a short string. At 9.50 track right through UDYAM REG., GST NUMBER and LOCAL LICENSE with three green checks, then ONLINE // LOW COST. At 14.50 tilt down to LATHE / CNC and 3-PHASE POWER. Plug both traces into the meter, fill to 75% and end on a 2% push. Keep red exclusively on REC. Leave the meter available for the next shot.

## Sound and delivery

- Work at 48 kHz stereo. Preserve the supplied VO as its own track. Check whether a word crosses the clip boundary before applying fades. Never add a replacement narrator without authorization. With no VO, make an effects-only mix unless the brief calls for narration.
- Shape quiet ambience, movement and contact separately. Build a paper slide from band-limited noise, a click from a short high transient, a landing from a pitch-dropping 60–110 Hz pulse plus a paper tick. Let a sweep crest with peak camera speed. Align stamp, latch and mechanical contacts to visible impact within one frame. Pan subtly toward the object, vary repeated ticks, duck effects under speech and check on a phone speaker. As a starting point aim for −16 LUFS integrated and true peak below −1 dBTP. Measure the encoded mix.
- For a CPU implementation, use Python with Skia paths, NumPy, OpenCV, SciPy and FFmpeg or equivalent tools. Cache fonts, paper textures and detailed static geometry. Render deterministic, zero-based numbered frames. Use one or two workers on an 8 GB machine. For a browser renderer seek to frame n from a fixed clock, wait for fonts, and capture offline. For AE or Blender use linked precomps or planes, one camera and the same frame markers. Identify the format actually delivered.
- Preview entry, lock, exit, peak blur, frame 0 and the final frame. Inspect new and previous clips joined together with sound. Check spelling, units, contrast, business logic, digits, contact shadows, occlusion, snapping, direction and restrained drift. Correct and rerender defects before encoding.
- Encode H.264 high profile, yuv420p, BT.709, CRF 16–18, constant fps, AAC stereo 48 kHz 256 kb/s and fast start. For the default render, feed exactly 600 RGB PNGs and a 960,000-sample-per-channel stereo WAV. Adapt the example to the actual source color space and length.

```sh
ffmpeg -v error -framerate 30 -start_number 0 -i frames/%04d.png -i Mix.wav -map 0:v:0 -map 1:a:0 -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -profile:v high -crf 17 -g 60 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -ar 48000 -ac 2 -b:a 256k -movflags +faststart master.mp4
ffmpeg -hide_banner -i master.mp4 -vn -af ebur128=peak=true -f null -
```

- For example, to reveal a 70% dial, compute u = progress(n/30, 0.79, 3.64), g = (1 − cos(πu))/2 and v = 70g. Draw a 3.6v degree arc and show round(v)%. Trigger each tick once as v passes its threshold. Use snap for a separate badge arriving on the dial.
- If using Python, save the optional embedded module below as `paper.py` in the project. Use it for snap, settle, shutter times and rupee formatting. Run `python3 paper.py master.mp4` in the export directory. Use `--seconds`, `--fps`, `--width`, `--height` for other integer-rate formats. Use `--silent` only when audio is intentionally absent. With other tools perform the same checks manually.
- Verify actual decoded frame count, timestamps, size, audio start and duration, sample rate, codecs and consecutive duplicate frames. Investigate any duplicates. Inspect apparent freezes, tiny text, clipped syllables, ghost numerals and silent audio separately. A file probe cannot judge those. Seek and replay the exported file.
- Deliver accessible files, a concise format summary and genuine limitations. When editable source is requested, include relative paths, exact dependencies, licensed assets, cue sheet, render command, separate VO if permitted, effects, mix and a last-frame reference. Keep private user audio and project data out of reusable skills. Report only checks actually run.

## Example request

“Use this guide with the attached Hindi VO. Continue from the last frame where the CAPEX meter reads 75%. Let its line fold into the edge of a purchase order. Reveal only the costs spoken in the VO. Make a 20-second single take with a rendered MP4 and editable source.”

## Worked example on a different topic

Use these hypothetical values only for the example. At 30 fps, a 12 s film has 360 frames. Follow the receipt as it becomes a timesheet.

| Frame interval | Action | Sound |
|---|---|---|
| [0, 33) | Unroll the receipt and move toward the first line. | Soft paper friction |
| [33, 141) | Lock SALE ₹1,25,000 at 1.10 s. Open the pleat below. | Printer click |
| [141, 264) | At 4.70 s reveal MATERIAL −₹85,000. Keep the first line visible. | Fold and catch |
| [264, 330) | At 8.80 s settle on ₹40,000 BEFORE OTHER EXPENSES. Avoid calling the balance profit. | Padded stamp |
| [330, 360) | Unfold the perforation into a WAGES timesheet. | Light crease |

## Optional Python helper

Use Python 3 with FFmpeg and ffprobe available on PATH. Import the easing and amount functions into the renderer. Run the module on the encoded MP4 for technical checks. The module tests an existing export. It does not generate the finished film. For the worked example use `python3 paper.py reel.mp4 --seconds 12`. A nonzero exit calls for inspection. If code execution is unavailable, follow the manual checklist above.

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
