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

