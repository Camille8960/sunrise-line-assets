#!/usr/bin/env python3
"""昇揚 每週社群圖卡產生器（2026-12-05 起：FB、IG、Threads 不同形態）
用法: python3 -I build_long.py spec.json outdir
輸出: <prefix>_fb.png（FB 單張重點圖）、<prefix>_ig_1..5.png（IG 大字輪播）、texts.json
每篇欄位: file_prefix, region, label, title_html, sub, src, captions{fb,ig,threads,threads_reply}
  fb_rows: 3 列 [小標, 重點]
  ig_slides: 3 張 {tag, big, head, note}，一張只講一個重點
Threads 不配圖。
"""
import json, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_week import qr_uri, last, sp, tag, GOLD

def captions(p):
    c = p["captions"]
    out = {k: c[k].strip() for k in ("fb", "ig", "threads", "threads_reply")}
    for k, v in out.items():
        assert v, f"{p['file_prefix']}: captions.{k} 是空的"
        limit = {"ig": 2200, "threads": 500, "threads_reply": 500}.get(k)
        assert not limit or len(v) <= limit, f"{p['file_prefix']}: captions.{k} 超過 {limit} 字（{len(v)}）"
    return out

def fb_image(p):
    h = tag(p["label"]) + f'<div class=h2 style="font-size:62px;margin-top:32px">{p["title_html"].replace("<br>", "") if "fb_title" not in p else p["fb_title"]}</div>'
    for k, v in p["fb_rows"]:
        h += (f'<div style="border-top:2px solid #3A3D46;margin-top:30px;padding-top:24px">'
              f'<div style="font-size:34px;color:{GOLD};font-weight:700">{k}</div>'
              f'<div style="font-size:42px;line-height:1.45;font-weight:700;margin-top:8px">{v}</div></div>')
    return h + "<style>.foot span+span{display:none}</style>"

def ig_cover(p):
    return (sp(190) + tag(p["label"]) + f'<div class=h1 style="font-size:104px">{p["title_html"]}</div>'
            f'<div class=sub style="font-size:44px"><b style="color:{GOLD}">滑動看重點 →</b></div>')

def ig_point(s):
    size = 230 if len(s["big"]) <= 5 else 170
    return (sp(150) + tag(s["tag"]) +
            f'<div style="font-size:{size}px;font-weight:900;color:{GOLD};line-height:1.15;margin-top:80px;white-space:nowrap">{s["big"]}</div>'
            f'<div style="font-size:68px;font-weight:900;line-height:1.45;margin-top:48px">{s["head"]}</div>'
            f'<div style="font-size:42px;line-height:1.65;color:#B9B4A9;margin-top:44px">{s["note"]}</div>')

def main(spec_path, out):
    spec = json.load(open(spec_path, encoding="utf-8")); uri = qr_uri()
    posts, texts = [], {}
    for p in spec["posts"]:
        key = p["file_prefix"]
        posts.append({"key": key + "_fb", "slides": [{"html": fb_image(p), "src": p["src"]}]})
        slides = [{"html": ig_cover(p)}] + [{"html": ig_point(s)} for s in p["ig_slides"]]
        slides[-1]["src"] = p["src"]
        slides.append({"html": last(p["region"], uri)})
        posts.append({"key": key + "_ig", "slides": slides})
        texts[key] = captions(p)
    os.makedirs(out, exist_ok=True)
    tmp = os.path.join(out, "_render.json")
    json.dump({"posts": posts}, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.check_call([sys.executable, "-I", os.path.join(here, "render_market.py"), tmp, out])
    os.remove(tmp)
    for p in spec["posts"]:
        k = p["file_prefix"]
        os.replace(os.path.join(out, k + "_fb_1.png"), os.path.join(out, k + "_fb.png"))
    json.dump(texts, open(os.path.join(out, "texts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
