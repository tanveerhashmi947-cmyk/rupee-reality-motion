import json
import unittest
from pathlib import Path
from plan import plan


class Planning(unittest.TestCase):
    def test_ten_minutes(self):
        p = plan(seconds=600)
        self.assertEqual((p["parts"], p["total_frames"]), (30, 18000))
        self.assertEqual(p["mode"], "estimate_only")
        self.assertEqual(p["groups"][-1]["samples_48k"][1], 28800000)

    def test_pauses(self):
        p = plan(json.loads(Path(__file__).with_name("example.json").read_text(encoding="utf-8")))
        self.assertEqual([x["seconds"] for x in p["groups"]], [18.7, 22.6])
        self.assertEqual([x["cue_ids"] for x in p["groups"]], [[1, 2, 3], [4, 5]])

    def test_full_length_timed(self):
        cues = [{"end": i, "safe": i % 17 != 0} for i in range(1, 601)]
        p = plan(cues, fps=29)
        groups = p["groups"]
        self.assertEqual(groups[0]["frames"][0], 0)
        for left, right in zip(groups, groups[1:]):
            for key in ("frames", "samples_48k"):
                self.assertEqual(left[key][-1], right[key][0])
            self.assertTrue(cues[left["cue_ids"][-1]-1]["safe"])
        self.assertEqual(groups[-1]["frames"][1], 17400)
        self.assertEqual(groups[-1]["samples_48k"][1], 28800000)

    def test_no_padding_or_forced_split(self):
        self.assertEqual(plan(seconds=9)["total_frames"], 270)
        p = plan([{"end": 20, "safe": False}, {"end": 39}])
        self.assertEqual(p["parts"], 1)
        self.assertIn("review", p["groups"][0])

    def test_duplicates(self):
        a = dict(subject="TRAIN", action="Leaves ", end=3)
        b = dict(subject=" train", action="leaves", end=7, callback="memory")
        self.assertEqual(plan([a,b])["review"][0]["reason"], "memory")
        self.assertEqual(plan([b], history=[a])["review"][0]["previous"], "history 1")
        self.assertFalse(plan([a, dict(b,action="returns")])["review"])

    def test_bad_input(self):
        for cues in ([], [{"end": 0}], [{"end": 5}, {"end": 4}],
                     [{"end": 1, "safe": False}], [{"end": 2, "safe": "no"}]):
            with self.assertRaises(ValueError):
                plan(cues)


if __name__ == "__main__":
    unittest.main()
