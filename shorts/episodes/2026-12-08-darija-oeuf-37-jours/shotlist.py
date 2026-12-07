"""Shot list of the darija egg video. Times are seconds in the voice (see assets/voice/words.json).
media: ("p", photo id, fx, fy, "in"|"out")  or  ("v", video id, start seconds, fx)
overlay: dict(kind="big"|"lab"|"icon", text=..., at=seconds, y=px, size=px, white=False, hold=seconds)
"""
import json
import os
import re
import unicodedata

_EP = os.path.dirname(os.path.abspath(__file__))
_W = json.load(open(os.path.join(_EP, "assets/voice/words.json")))["words"]


def _n(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^ء-ي0-9]", "", s)


def wt(word, k=0):
    """start time of the k-th occurrence of a word in the voice"""
    hits = [w["start"] for w in _W if _n(w["word"]) == _n(word)]
    return round(hits[k], 2)


def big(text, at, y=250, size=330, hold=2.2):
    return dict(kind="big", text=text, at=at, y=y, size=size, hold=hold)


def lab(text, at, y=330, size=104, white=False, hold=2.4):
    return dict(kind="lab", text=text, at=at, y=y, size=size, white=white, hold=hold)


SHOTS = [
    dict(t0=0.0, t1=2.4, media=('p', 4120567, 0.5, 0.5, 'in'), ov=[]),
    dict(t0=2.4, t1=5.5, media=('v', 58653, 3.0, 0.5), ov=[big("37", wt("سبعة")), lab("يوم", wt("يوم"), y=640, size=150, white=True, hold=1.6)]),
    dict(t0=5.5, t1=9.0, media=('p', 2209048, 0.5, 0.35, 'out'), ov=[lab("خالي السالك", wt("خالي"), y=300, size=118, hold=2.2)]),
    dict(t0=9.0, t1=11.5, media=('p', 1490774, 0.5, 0.5, 'in'), ov=[lab("مسلوق ومقشّر", wt("ومقشّر"), y=320, hold=1.8)]),
    dict(t0=11.5, t1=13.3, media=('p', 949912, 0.5, 0.5, 'in'), ov=[]),
    dict(t0=13.3, t1=15.0, media=('p', 2913054, 0.5, 0.5, 'out'), ov=[lab("تاريخ الصلاحية", wt("تاريخ"), y=320, size=100, hold=1.5)]),
    dict(t0=15.0, t1=16.3, media=('p', 10005692, 0.5, 0.3, 'in'), ov=[lab("أكثر من شهر", wt("شهر"), y=320, hold=1.2)]),
    dict(t0=16.3, t1=19.6, media=('p', 1265696, 0.5, 0.5, 'in'), ov=[]),
    dict(t0=19.6, t1=21.9, media=('p', 2404597, 0.5, 0.5, 'out'), ov=[]),
    dict(t0=21.9, t1=24.3, media=('p', 827, 0.5, 0.5, 'in'), ov=[big("؟", wt("يخسرش"), y=240, size=520, hold=1.6)]),
    dict(t0=24.3, t1=27.4, media=('p', 647531, 0.5, 0.5, 'in'), ov=[lab("السر؟", wt("السر"), y=320, size=130, hold=1.8)]),
    dict(t0=27.4, t1=31.8, media=('p', 943413, 0.5, 0.5, 'out'), ov=[lab("معلومة مثيرة!", wt("مثيرة"), y=320, size=116, hold=2.4)]),
    dict(t0=31.8, t1=34.5, media=('p', 944495, 0.5, 0.5, 'in'), ov=[lab("شركات", wt("شركات"), y=320, hold=1.6)]),
    dict(t0=34.5, t1=37.5, media=('p', 2618252, 0.5, 0.5, 'in'), ov=[lab("صناعي ونظيف", wt("صناعية"), y=320, hold=1.9)]),
    dict(t0=37.5, t1=43.6, media=('p', 3524355, 0.85, 0.5, 'in'), ov=[lab("تفريغ الهواء", wt("بالتفريغ"), y=320, hold=3.0)]),
    dict(t0=43.6, t1=48.9, media=('p', 3524355, 0.5, 0.5, 'in'), ov=[lab("مدة الصلاحية", wt("الصلاحية", 1), y=320, hold=2.4)]),
    dict(t0=48.9, t1=49.9, media=('p', 5829525, 0.5, 0.4, 'in'), ov=[lab("التبريد", wt("بالتبريد"), y=320, hold=1.0)]),
    dict(t0=49.9, t1=50.5, media=('p', 2404597, 0.7, 0.6, 'in'), ov=[lab("النظافة", wt("والنظافة"), y=320, hold=0.6)]),
    dict(t0=50.5, t1=52.6, media=('p', 5453189, 0.5, 0.5, 'in'), ov=[lab("المراقبة", wt("والمراقبة"), y=320, hold=2.0)]),
    dict(t0=52.6, t1=55.3, media=('p', 3891755, 0.5, 0.5, 'in'), ov=[lab("فرنسا", wt("ففرنسا"), y=320, size=140, hold=1.8)]),
    dict(t0=55.3, t1=58.4, media=('p', 7872787, 0.5, 0.5, 'out'), ov=[]),
    dict(t0=58.4, t1=60.9, media=('p', 2209048, 0.55, 0.6, 'in'), ov=[big("37", wt("لسبعة"), y=230, size=380, hold=2.1), lab("يوم", wt("يوم", 1), y=650, size=150, white=True, hold=1.2)]),
    dict(t0=60.9, t1=62.8, media=('p', 4120567, 0.15, 0.5, 'in'), ov=[big("4°", wt("ربعة"), y=250, size=400, hold=1.8)]),
    dict(t0=62.8, t1=64.5, media=('v', 58653, 10.0, 0.5), ov=[lab("السلق", wt("فالسلق"), y=320, size=130, hold=1.5)]),
    dict(t0=64.5, t1=66.3, media=('p', 2404597, 0.3, 0.5, 'in'), ov=[lab("التفريغ", wt("فالتفريغ"), y=320, size=130, hold=1.6)]),
    dict(t0=66.3, t1=69.8, media=('p', 1510449, 0.5, 0.5, 'in'), ov=[lab("التبريد", wt("والتبريد"), y=320, size=130, hold=1.6)]),
    dict(t0=69.8, t1=72.3, media=('p', 4120567, 0.35, 0.5, 'in'), ov=[big("؟", wt("سؤال"), y=240, size=520, hold=2.0)]),
    dict(t0=72.3, t1=76.2, media=('v', 67404, 2.0, 0.5), ov=[lab("فالدار", wt("فالدار"), y=320, size=130, hold=1.6)]),
    dict(t0=76.2, t1=79.8, media=('p', 2913054, 0.35, 0.5, 'out'), ov=[lab("كميات كبيرة", wt("بكميات"), y=320, hold=2.2)]),
    dict(t0=79.8, t1=82.4, media=('p', 3183410, 0.5, 0.5, 'in'), ov=[lab("نكتشف أكثر", wt("نكتشف"), y=320, hold=1.6)]),
    dict(t0=82.4, t1=86.6, media=('p', 2096329, 0.5, 0.5, 'in'), ov=[lab("الصناعات الغذائية", wt("الصناعات"), y=320, size=96, hold=2.4)]),
    dict(t0=86.6, t1=90.2, media=('p', 960622, 0.4, 0.5, 'out'), ov=[lab("التعليقات", wt("فالتعليقات"), y=320, size=126, white=True, hold=1.8)]),
    dict(t0=90.2, t1=92.6, media=('p', 4120567, 0.7, 0.5, 'out'), ov=[dict(kind="icon", text="like", at=wt("بلايك") - 0.3, y=260, size=360, hold=0.9)]),
    dict(t0=92.6, t1=96.0, media=('p', 1265696, 0.75, 0.5, 'in'), ov=[dict(kind="icon", text="bell", at=wt("وتابعوني"), y=260, size=360, hold=2.6)]),
    dict(t0=96.0, t1=99.88, media=('p', 1265696, 0.4, 0.5, 'out'), ov=[big("خالي السالك", wt("خالي", 1), y=330, size=165, hold=3.6), lab("والسلام عليكم", wt("والسلام"), y=700, size=108, white=True, hold=2.4)]),
]
TRANS = [None] + [("whip", "zoom", "flash")[i % 3] for i in range(len(SHOTS) - 1)]
KW = {"البيض", "مسلوق", "ومقشر", "المسلوق", "والمقشر", "سبعة", "وتلاتين", "يوم", "لسبعة", "شهر", "السر", "مثيرة", "الهوائي", "بالتفريغ", "التبريد",
      "بالتبريد", "والتبريد", "النظافة", "والنظافة", "المراقبة", "والمراقبة", "فرنسا", "ففرنسا", "ربعة", "درجات", "فالسلق", "فالتفريغ", "سؤال",
      "بلايك", "وتابعوني", "خالي", "السالك", "التعليقات", "فالتعليقات", "كميات", "بكميات"}
CHAPTERS = [0.0, 27.4, 69.8]
PUNCH = [(3.28, 1.07), (22.55, 1.06), (29.56, 1.07), (58.62, 1.07), (61.13, 1.07), (71.32, 1.06), (96.96, 1.05)]
