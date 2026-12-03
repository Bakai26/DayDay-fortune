# @daydayfortune auto-post plan

One post per day, ~08:37 HKT, to Instagram (image + long caption) and Threads (image + ≤500-char caption).
Before writing, read `posted-log.json` so no topic repeats. If today's date (HKT) is already in the log, do nothing.

## Fixed-date posts (take priority on that date)
| Date (HKT) | Topic | Theme |
|---|---|---|
| 2026-12-07 | 子月飛星（大雪起）— draft below | ink |
| 2026-12-21 | 冬至：一陽初生，冬至前執屋、做冬習俗同意義 (冬至 = 12-22) | paper |
| 2027-01-05 | 丑月飛星（小寒起） | ink |
| 2027-02-03 | 立春前：2027 丁未年九宮飛星全年總覽 | ink |
| 2027-02-04 | 立春：正式入丁未年，拜太歲／安太歲 | paper |

## Rotation for other days (cycle in this order, pick next unused sub-topic)
1. **2027 丁未流年** (ink): 年五行特質（丁火＋未土，火土燥）、太歲方/歲破/三煞、各方位飛星逐個講、2027 適合做咩
2. **12生肖 2027 運程** (ink): 一日一至兩個生肖（事業、財運、感情、健康、開運建議），由鼠到豬
3. **八宅風水** (paper): 東四命/西四命、四吉方（生氣、天醫、延年、伏位）、四凶方（絕命、五鬼、六煞、禍害）、大門/床頭/書枱點對吉方、東四宅西四宅
4. **家居風水** (paper): 書枱/home office、客廳、浴室、露台、鏡、植物、魚缸、年尾大掃除
5. **八字教學** (ink): 延續楊師傅進階系列（十神性情、格局、身強身弱、流年應期、神煞真假等）

## Verified facts (use these, don't recompute)
- 2026 丙午年 year stars: 中1, 西北2, 西3, 東北4, 南5, 北6, 西南7, 東8, 東南9
- 子月 (12-07 → 01-05) month stars: 中7, 西北8, 西9, 東北1, 南2, 北3, 西南4, 東5, 東南6
  - 南 = 年五黃＋月二黑「二五交加」最凶；東北 = 年四＋月一「一四同宮」文昌最旺；東 = 年八白撞月五黃，財氣反覆
- 丑月 (01-05 → 02-04) month stars: 中6, 西北7, 西8, 東北9, 南1, 北2, 西南3, 東4, 東南5
- 2027 丁未年 year stars (from 立春 02-04): 中9, 西北1, 西2, 東北3, 南4, 北5, 西南6, 東7, 東南8
  - 五黃 正北；二黑 正西；太歲 西南（未）；歲破 東北（丑）；三煞 正西（申酉戌）
  - 寅月 2027 month star centre = 5
- 2027 犯太歲: 羊值、牛沖、狗刑破、鼠害；合太歲: 馬（六合）、兔豬（三合）
- CNY 2027 = 02-06；立春 = 02-04；大雪 12-07；冬至 12-22；小寒 01-05
- If a fact isn't listed here and you're not sure, leave it out rather than guess.

## Style (match existing feed)
- Cantonese 口語, Traditional Chinese, 楊師傅 voice. Hook question or 「同樣一個X，有人…有人…」opening.
- Structure: hook → 核心一句 → 分點（emoji 或 ・） → 實戰例子 → 古訣 or 「師傅一句」→ CTA（DM師傅 📩 / masteryeungfengshui.com）→ 5–8 hashtags（always #風水命理 #楊公館）.
- IG caption 800–1800 chars. Threads ≤500 chars (shortened version, same image).
- No fear-mongering; frame 禁忌 as practical life advice. No medical/financial guarantees.

## Draft: 子月飛星 (2026-12-07)
Title on image: 子月飛星／大雪起　九宮重新洗牌. Sections: 最須留意 正南（二五交加）; 最旺 東北（一四同宮）; 其餘 正東、西北、正西. Caption already drafted in chat:
子月飛星　十二月七日大雪起 / 上個月講過，年星定底色，月星定起伏… 小寒（1 月 5 日）轉月，到時再更新。 #風水 #九宮飛星 #流月飛星 #子月 #大雪
(Write the full caption from the facts above.)

## How to post
1. `python3 render.py posts/DATE-slug.json posts/DATE-slug.jpg` (spec format in render.py; theme paper|ink; ≤6 rows per section, ≤2 sections; keep row text ≤22 chars).
2. Read the JPG to check nothing overflows; fix and re-render if needed.
3. Commit + push to main. Image URL: https://raw.githubusercontent.com/Bakai26/DayDay-fortune/main/posts/DATE-slug.jpg
4. Windsor.ai for Social Media: instagram `create_image_post` (account 17841452250977710, with alt_text); threads `create_image_post` (account 28661228393553580).
5. Append to posted-log.json {date, topic, series, image, ig_media_id, threads_media_id}; commit + push.
