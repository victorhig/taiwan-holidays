#!/usr/bin/env python3
"""產生台灣國定假日 ICS 行事曆。

資料依據：紀念日及節日實施條例（總統 114.5.28 公布）＋
行政院人事行政總處「政府行政機關辦公日曆表」（含 115 年 12 月與 116 年全年）。
2026 年 12 月及 2027 年均無調整放假、無補行上班日。

用法：
    python3 make_taiwan_holiday_ics.py                 # 輸出 2027-taiwan-holidays.ics
    python3 make_taiwan_holiday_ics.py -o 其他檔名.ics
"""

from __future__ import annotations

import argparse
import datetime as dt
from dataclasses import dataclass, field
from pathlib import Path

CRLF = "\r\n"
TZ = "Asia/Taipei"
UID_DOMAIN = "taiwan-holidays.local"
DTSTAMP = "20261228T000000Z"

WD = "一二三四五六日"  # Monday=0


@dataclass
class Holiday:
    """一個連續放假區塊（含週末）。start/end 使用慣例：end 為不含的結束日。"""

    start: dt.date
    end: dt.date
    summary: str
    lines: list[str] = field(default_factory=list)
    uid_slug: str = ""

    @property
    def days(self) -> int:
        return (self.end - self.start).days

    @property
    def uid(self) -> str:
        slug = self.uid_slug or f"{self.start:%Y%m%d}"
        return f"{slug}@{UID_DOMAIN}"


def D(y: int, m: int, d: int) -> dt.date:
    return dt.date(y, m, d)


# ---------------------------------------------------------------------------
# 資料：依官方日曆表整理
# ---------------------------------------------------------------------------

def build_2027() -> list[Holiday]:
    y = 2027
    return [
        Holiday(
            D(2026, 12, 25), D(2026, 12, 28),
            "行憲紀念日連假（3天）",
            [
                "12/25（五）行憲紀念日",
                "12/26（六）、12/27（日）例假日",
            ],
            "constitution-day-2026",
        ),
        Holiday(
            D(y, 1, 1), D(y, 1, 4),
            "元旦連假（3天）",
            [
                "1/1（五）中華民國開國紀念日",
                "1/2（六）、1/3（日）例假日",
            ],
            "new-year-2027",
        ),
        Holiday(
            D(y, 2, 4), D(y, 2, 11),
            "農曆春節連假（7天）",
            [
                "2/4（四）除夕前一日（小年夜）",
                "2/5（五）除夕（農曆十二月末日）",
                "2/6（六）農曆正月初一",
                "2/7（日）農曆正月初二",
                "2/8（一）農曆正月初三",
                "2/9（二）初一逢週六，補假",
                "2/10（三）初二逢週日，補假",
            ],
            "lunar-new-year-2027",
        ),
        Holiday(
            D(y, 2, 27), D(y, 3, 2),
            "和平紀念日連假（3天）",
            [
                "2/28（日）和平紀念日",
                "2/28 逢週日，3/1（一）補假",
            ],
            "peace-memorial-day-2027",
        ),
        Holiday(
            D(y, 4, 3), D(y, 4, 7),
            "兒童節及清明節連假（4天）",
            [
                "4/4（日）兒童節",
                "4/5（一）清明節（民族掃墓節）",
                "4/6（二）兒童節逢週日，於清明節次日補假",
            ],
            "childrens-and-tomb-sweeping-day-2027",
        ),
        Holiday(
            D(y, 4, 30), D(y, 5, 3),
            "勞動節連假（3天）",
            [
                "5/1（六）勞動節",
                "5/1 逢週六，4/30（五）補假",
            ],
            "labor-day-2027",
        ),
        Holiday(
            D(y, 6, 9), D(y, 6, 10),
            "端午節",
            ["6/9（三）端午節（農曆五月初五），放假1日"],
            "dragon-boat-festival-2027",
        ),
        Holiday(
            D(y, 9, 15), D(y, 9, 16),
            "中秋節",
            ["9/15（三）中秋節（農曆八月十五），放假1日"],
            "mid-autumn-festival-2027",
        ),
        Holiday(
            D(y, 9, 28), D(y, 9, 29),
            "教師節（孔子誕辰紀念日）",
            ["9/28（二）孔子誕辰紀念日（教師節），放假1日"],
            "teachers-day-2027",
        ),
        Holiday(
            D(y, 10, 9), D(y, 10, 12),
            "國慶日連假（3天）",
            [
                "10/10（日）國慶日",
                "10/10 逢週日，10/11（一）補假",
            ],
            "national-day-2027",
        ),
        Holiday(
            D(y, 10, 23), D(y, 10, 26),
            "臺灣光復暨金門古寧頭大捷紀念日連假（3天）",
            [
                "10/25（一）臺灣光復暨金門古寧頭大捷紀念日",
                "10/23（六）、10/24（日）例假日",
            ],
            "restoration-day-2027",
        ),
        Holiday(
            D(y, 12, 24), D(y, 12, 27),
            "行憲紀念日連假（3天）",
            [
                "12/25（六）行憲紀念日",
                "12/25 逢週六，12/24（五）補假",
            ],
            "constitution-day-2027",
        ),
        Holiday(
            D(y, 12, 31), D(2028, 1, 3),
            "2028 元旦連假（3天）",
            [
                "2028/1/1（六）中華民國開國紀念日",
                "2028/1/1 逢週六，2027/12/31（五）補假",
                "2028/1/2（日）例假日",
            ],
            "new-year-2028",
        ),
    ]


# ---------------------------------------------------------------------------
# ICS 輸出
# ---------------------------------------------------------------------------

def escape_text(s: str) -> str:
    return (
        s.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def fold_line(line: str, limit: int = 75) -> str:
    """依 RFC 5545 折行：每行不超過 75 octets，續行為空白開頭，不切斷 UTF-8 字元。"""
    out: list[str] = []
    cur = ""
    cur_bytes = 0
    for ch in line:
        b = len(ch.encode("utf-8"))
        if cur_bytes + b > limit:
            out.append(cur)
            cur = " " + ch
            cur_bytes = 1 + b
        else:
            cur += ch
            cur_bytes += b
    out.append(cur)
    return CRLF.join(out)


def render(h: Holiday, now_stamp: str) -> str:
    desc = "\\n".join(escape_text(x) for x in h.lines)
    desc += (
        "\\n"
        + escape_text(
            "－"
            "本行事曆自行整理，僅供個人規劃參考；"
            "政府機關依人事行政總處辦公日曆表，"
            "民間企業放假依勞動基準法辦理，調移須經勞資協商。"
        )
    )
    props = [
        "BEGIN:VEVENT",
        f"UID:{h.uid}",
        f"DTSTAMP:{now_stamp}",
        f"DTSTART;VALUE=DATE:{h.start:%Y%m%d}",
        f"DTEND;VALUE=DATE:{h.end:%Y%m%d}",
        f"SUMMARY:{escape_text(h.summary)}",
        f"DESCRIPTION:{desc}",
        "CATEGORIES:國定假日,連假",
        "TRANSP:TRANSPARENT",
        "STATUS:CONFIRMED",
        "SEQUENCE:0",
        "END:VEVENT",
    ]
    return CRLF.join(fold_line(p) for p in props)


def render_calendar(holidays: list[Holiday], cal_name: str, stamp: str) -> bytes:
    header = [
        "BEGIN:VCALENDAR",
        "PRODID:-//victor//Taiwan Holidays//ZH-TW//EN",
        "VERSION:2.0",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{escape_text(cal_name)}",
        f"X-WR-TIMEZONE:{TZ}",
        "X-WR-CALDESC:"
        + escape_text(
            "台灣國定假日（含 2026 年 12 月與 2027 年）。"
            "依紀念日及節日實施條例與行政院人事行政總處辦公日曆表整理，"
            "無補行上班日。"
        ),
        "REFRESH-INTERVAL;VALUE=DURATION:P7D",
        "X-PUBLISHED-TTL:P7D",
    ]
    parts = [CRLF.join(fold_line(p) for p in header)]
    parts += [render(h, stamp) for h in holidays]
    parts.append("END:VCALENDAR")
    return (CRLF.join(parts) + CRLF).encode("utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("-o", "--output", default="2027-taiwan-holidays.ics")
    ap.add_argument("--name", default="台灣國定假日")
    args = ap.parse_args()

    holidays = build_2027()
    holidays.sort(key=lambda h: h.start)

    out = Path(args.output)
    out.write_bytes(render_calendar(holidays, args.name, DTSTAMP))

    print(f"寫入 {out.resolve()}（{out.stat().st_size} bytes，{len(holidays)} 個事件）")
    for h in holidays:
        s, e = h.start, h.end - dt.timedelta(days=1)
        print(f"  {s}（{WD[s.weekday()]}）~ {e}  {h.days} 天  {h.summary}")


if __name__ == "__main__":
    main()
