"""Group timestamped narration at approved pauses and flag repeated visual choices."""
import argparse
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def quantize(value, rate):
    t = Decimal(str(value))
    if not t.is_finite() or t < 0:
        raise ValueError("Use finite non-negative seconds")
    return int((t * rate).to_integral_value(rounding=ROUND_HALF_UP))


def normalized(text):
    return " ".join(str(text or "").lower().split())


def review(cues, history=()):
    """Exact normalized matches only. Human review is still required."""
    seen, alerts = {}, []
    fields = ("subject", "action", "framing", "transition")
    for source, records in (("history", history), ("cue", cues)):
        for number, row in enumerate(records, 1):
            if not isinstance(row, dict):
                raise ValueError("Each cue must be an object")
            record = [normalized(row.get(k)) for k in fields]
            for a, b in ((0, 1), (2, 3), (1, 2)):
                if not record[a] or not record[b]:
                    continue
                key = (a, b, record[a], record[b])
                if key in seen and source == "cue":
                    alerts.append(dict(cue=number, previous=seen[key],
                                       repeated=[fields[a], fields[b]],
                                       reason=row.get("callback", "")))
                seen[key] = f"{source} {number}"
    return alerts


def boundaries(ends, target):
    """Minimize total squared length error. All candidate ends are approved."""
    points = [0] + ends
    costs = [0]
    parents = [-1]
    for j in range(1, len(points)):
        best = None
        for i in range(j - 1, -1, -1):
            gap = points[j] - points[i]
            error = (gap - target) ** 2
            if gap >= target and best is not None and error > best[0]:
                break
            candidate = (costs[i] + error, i)
            if best is None or candidate < best:
                best = candidate
        cost, parent = best
        costs.append(cost)
        parents.append(parent)
    selected = []
    pos = len(points) - 1
    while pos:
        selected.append(points[pos])
        pos = parents[pos]
    return selected[::-1]


def plan(cues=None, seconds=None, fps=30, target="20", history=()):
    if not isinstance(fps, int) or fps < 1:
        raise ValueError("fps must be a positive integer")
    goal = quantize(target, fps)
    if goal < 1:
        raise ValueError("Target must cover at least a frame")
    if (cues is None) == (seconds is None):
        raise ValueError("Supply cues or a runtime")
    if not isinstance(history, list) and history != ():
        raise ValueError("History must be a list")
    provisional = cues is None
    if provisional:
        total = quantize(seconds, fps)
        if total < 1:
            raise ValueError("Runtime must cover at least a frame")
        # An estimate for resource planning only. Never use it to cut a voice track.
        count = max(1, (2 * total + goal) // (2 * goal))
        stops = [(i * total + count // 2) // count for i in range(1, count + 1)]
        alerts = []
    else:
        if not isinstance(cues, list) or not cues:
            raise ValueError("Expected a non-empty list of cues")
        alerts = review(cues, history)
        allowed, ends = [], []
        for i, cue in enumerate(cues, 1):
            if "end" not in cue:
                raise ValueError(f"Missing end at cue {i}")
            frame = quantize(cue["end"], fps)
            if frame <= (ends[-1] if ends else 0):
                raise ValueError(f"Cue {i} must advance by at least one frame")
            ends.append(frame)
            if not isinstance(cue.get("safe", True), bool):
                raise ValueError("safe must be true or false")
            if cue.get("safe", True):
                allowed.append(frame)
        total = ends[-1]
        if not allowed or allowed[-1] != total:
            raise ValueError("Include the full ending and mark the last cue safe")
        stops = boundaries(allowed, goal)
    groups = []
    start = index = 0
    for number, stop in enumerate(stops, 1):
        def sample(n):
            return (2 * n * 48000 + fps) // (2 * fps)
        item = dict(part=number, frames=[start, stop], samples_48k=[sample(start), sample(stop)],
                    seconds=round((stop-start)/fps, 6))
        if not provisional:
            first = index
            while index < len(ends) and ends[index] <= stop:
                index += 1
            item["cue_ids"] = list(range(first + 1, index + 1))
            if stop - start > goal * 1.5:
                item["review"] = "Long take. Keep intact or locate another safe pause."
        groups.append(item)
        start = stop
    return dict(mode="estimate_only" if provisional else "timed_cues", fps=fps,
                total_frames=total, parts=len(groups), groups=groups, review=alerts)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--cues", type=Path, help="JSON list with absolute end seconds")
    source.add_argument("--seconds", help="Provisional runtime estimate only")
    p.add_argument("--history", type=Path, help="Earlier creative notes in cue-list format")
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--target", default="20", help="Preferred render duration in seconds")
    args = p.parse_args()
    def load(path):
        return json.loads(path.read_text(encoding="utf-8-sig"), parse_float=Decimal)
    try:
        if args.history and not args.cues:
            p.error("Use --history with --cues")
        result = plan(load(args.cues) if args.cues else None, args.seconds, args.fps,
                      args.target, load(args.history) if args.history else [])
        print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    except (ValueError, ArithmeticError, OSError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
