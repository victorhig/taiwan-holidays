# 台灣國定假日行事曆（ICS）

台灣國定假日 ICS 行事曆，依《紀念日及節日實施條例》（總統 114.5.28 公布）與行政院人事行政總處「政府行政機關辦公日曆表」整理。

- 連續放假區塊合併顯示（含鄰近週末），事件皆設為 `TRANSP:TRANSPARENT`（不佔用忙線時間）
- 採 RFC 5545 折行格式與穩定 UID，無宣傳活動
- 涵蓋 2026 年 12 月（行憲紀念日）與 2027 年（民國 116 年）全年，共 13 個連假／假日區塊，無調整放假與補行上班日

## 訂閱網址

- **2027 年固定網址**：`https://victorhig.github.io/taiwan-holidays/2027-taiwan-holidays.ics`
- **最新年度別名**：`https://victorhig.github.io/taiwan-holidays/latest.ics`
- **`webcal://` 訂閱（Apple 行事曆等）**：`webcal://victorhig.github.io/taiwan-holidays/2027-taiwan-holidays.ics`

### Google 行事曆訂閱方式

1. 開啟 Google 行事曆網頁版。
2. 左側「其他日曆」旁按 `+` →「**透過網址新增**」。
3. 貼上上方 `https://` 網址，按「新增日曆」。

## 本機重新產生

`make_taiwan_holiday_ics.py` 為資料與產出正本：

```bash
python3 make_taiwan_holiday_ics.py
cp 2027-taiwan-holidays.ics latest.ics
```

## 資料來源

- 行政院人事行政總處〈116 年政府行政機關辦公日曆表〉：https://www.dgpa.gov.tw/information?uid=41&pid=12982
- 本行事曆僅供個人規劃參考；政府機關依人事行政總處辦公日曆表，民間企業放假依《勞動基準法》辦理，調移須經勞資協商。
