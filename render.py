"""Render a daydayfortune post card (1080x1350 JPEG) from a JSON spec.

Usage: python3 render.py spec.json out.jpg
spec = {"theme": "paper" | "gold", "kicker": "...", "title": "...(may contain <br>)", "tag": "...",
        "sections": [{"label": "...", "rows": [["粗體", "說明"], ...]}],
        "quote": "...", "footer": "@daydayfortune"}
paper = cream paper, black serif, red labels (home feng shui style)
gold  = warm champagne, deep-red headings, gold frame (八字 / 流年 / 生肖 style)
ink   = retired (owner: no dark black backgrounds); now renders as gold
"""
import json, sys, html
from playwright.sync_api import sync_playwright

BASE = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:"Noto Serif CJK HK","Noto Serif CJK TC",serif}
.hd{padding:96px 90px 20px;text-align:center}
.kick{font-size:28px;letter-spacing:4px;font-family:"Noto Sans CJK HK",sans-serif;font-weight:700}
.ttl{font-size:80px;font-weight:900;margin-top:22px;line-height:1.25;letter-spacing:4px}
.rule{width:180px;height:2px;margin:30px auto 0}
.tag{position:absolute;right:0;top:110px;color:#fff;font-size:26px;font-weight:700;padding:10px 26px 10px 22px;background:#B8322A;font-family:"Noto Sans CJK HK",sans-serif}
.bd{padding:10px 90px 0}
.lab{font-size:34px;font-weight:900;margin-top:30px;padding-bottom:10px;letter-spacing:3px}
.row{display:flex;gap:26px;align-items:baseline;padding:16px 0}
.row b{font-size:34px;font-weight:900;white-space:nowrap;min-width:150px}
.row span{font-size:30px;line-height:1.5;font-family:"Noto Sans CJK HK",sans-serif}
.quote{margin:28px 90px 0;font-size:36px;text-align:center;line-height:1.5;font-weight:700}
.ft{position:absolute;left:90px;right:90px;bottom:44px;padding-top:18px;display:flex;justify-content:space-between;align-items:baseline;font-size:26px}
"""

THEMES = {
"paper": """
body{background:#EFE9DE;color:#1E1B18;background-image:radial-gradient(circle at 50% 0%,rgba(255,255,255,.55),transparent 60%)}
.kick{color:#B8322A}.ttl{color:#1E1B18}.rule{background:#1E1B18;opacity:.6}
.lab{color:#B8322A;border-bottom:1.5px solid rgba(30,27,24,.35)}
.row{border-bottom:1px dashed rgba(30,27,24,.2)}.row:last-child{border-bottom:0}
.row b{color:#1E1B18}.row span{color:#3B352F}
.quote{color:#1E1B18}.quote:before{content:"師傅一句";display:block;font-size:24px;color:#B8322A;letter-spacing:4px;margin-bottom:8px;font-family:"Noto Sans CJK HK",sans-serif}
.ft{border-top:1.5px solid rgba(30,27,24,.3);color:#8C8478}
""",
"gold": """
body{background:#F7EBD3;color:#3A2A1C;background-image:radial-gradient(circle at 50% 12%,rgba(255,250,238,.9),transparent 60%),linear-gradient(180deg,#F8EEDA,#F1DFBF)}
body:before{content:"";position:absolute;inset:28px;border:2px solid rgba(169,124,46,.55);pointer-events:none}
body:after{content:"";position:absolute;inset:38px;border:1px solid rgba(169,124,46,.3);pointer-events:none}
.kick{color:#A97C2E}.ttl{color:#8E2A20}.rule{background:#A97C2E}
.lab{color:#8E2A20;border-bottom:1.5px solid rgba(169,124,46,.6)}
.row{border-bottom:1px solid rgba(169,124,46,.25)}.row:last-child{border-bottom:0}
.row b{color:#8E2A20}.row b:before{content:"◆";color:#A97C2E;margin-right:12px;font-size:24px;vertical-align:4px}
.row span{color:#3A2A1C}
.quote{color:#8E2A20;border-top:1.5px solid rgba(169,124,46,.6);border-bottom:1.5px solid rgba(169,124,46,.6);padding:22px 0}
.ft{border-top:1.5px solid rgba(169,124,46,.45);color:#8A7356}
""",
"ink": """
body{background:#0E0D0B;color:#EDE4D0;background-image:radial-gradient(circle at 50% 18%,rgba(212,170,90,.10),transparent 55%)}
.kick{color:#D9B56A}.ttl{color:#F4ECD8}.rule{background:#C9A24E}
.lab{color:#E7C277;border-bottom:1.5px solid rgba(201,162,78,.5)}
.row{border-bottom:1px solid rgba(201,162,78,.18)}.row:last-child{border-bottom:0}
.row b{color:#E7C277}.row b:before{content:"•";color:#C9A24E;margin-right:12px}
.row span{color:#E4DAC4}
.quote{color:#E7C277;border-top:1.5px solid rgba(201,162,78,.5);border-bottom:1.5px solid rgba(201,162,78,.5);padding:22px 0}
.ft{border-top:1.5px solid rgba(201,162,78,.35);color:#A99C80}
""",
}

def build(spec):
    e = html.escape
    theme = spec.get("theme", "paper")
    if theme == "ink":  # dark theme retired at owner's request; render ink specs in light gold
        theme = "gold"
    p = [f'<div class="hd"><div class="kick">{e(spec.get("kicker",""))}</div>'
         f'<div class="ttl">{spec["title"]}</div><div class="rule"></div></div>']
    if spec.get("tag"):
        p.append(f'<div class="tag">{e(spec["tag"])}</div>')
    p.append('<div class="bd">')
    for s in spec.get("sections", []):
        p.append(f'<div class="lab">{e(s["label"])}</div>')
        for b, t in s["rows"]:
            p.append(f'<div class="row"><b>{e(b)}</b><span>{e(t)}</span></div>')
    p.append('</div>')
    if spec.get("quote"):
        p.append(f'<div class="quote">{e(spec["quote"])}</div>')
    p.append(f'<div class="ft"><span>好運日常 · 楊公館</span><span>{e(spec.get("footer","@daydayfortune"))}</span></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{THEMES[theme]}</style></head>'
            f'<body>{"".join(p)}</body></html>')

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.set_content(build(spec))
        pg.wait_for_timeout(300)
        pg.screenshot(path=sys.argv[2], type="jpeg", quality=92)
        b.close()
