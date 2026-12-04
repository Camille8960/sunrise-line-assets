#!/usr/bin/env python3
"""昇揚 每週社群輪播圖產生器（長文版：圖上字多；FB／IG／Threads 貼文文字各寫一版）
用法: python3 -I build_long.py spec.json outdir
輸出: outdir/<prefix>_1..5.png、<prefix>_threads_1.png 與 outdir/texts.json（fb / ig / threads / threads_reply）
每篇: 封面 / 內文頁（每頁 標籤+小標+段落）/ 聯絡頁（固定）
"""
import json, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_week import qr_uri, last, sp, tag, GOLD
P = lambda t: f'<div style="font-size:40px;line-height:1.7;color:#E6E2D8;margin-top:36px">{t}</div>'

def captions(p):
    """三平台貼文文字：由 spec 的 captions 欄位提供，這裡只檢查"""
    c = p["captions"]
    out = {k: c[k].strip() for k in ("fb", "ig", "threads", "threads_reply")}
    for k, v in out.items():
        assert v, f"{p['file_prefix']}: captions.{k} 是空的"
        limit = {"ig": 2200, "threads": 500, "threads_reply": 500}.get(k)
        assert not limit or len(v) <= limit, f"{p['file_prefix']}: captions.{k} 超過 {limit} 字（{len(v)}）"
    return out

def cover(p, swipe=True):
    more = f'<br><b style="color:{GOLD}">滑動看完整內容 →</b>' if swipe else ''
    return (sp(150) + tag(p["label"]) + f'<div class=h1 style="font-size:84px">{p["title_html"]}</div>'
            f'<div class=sub>{p["sub"]}{more}</div>')

def page(pg):
    h = sp(70) + tag(pg["tag"]) + f'<div class=h2 style="font-size:54px">{pg["heading"]}</div>'
    for t in pg["paras"]:
        h += P(t)
    return h

def main(spec_path, out):
    spec = json.load(open(spec_path, encoding="utf-8")); uri = qr_uri()
    posts, texts = [], {}
    for p in spec["posts"]:
        slides = [{"html": cover(p)}]
        for i, pg in enumerate(p["pages"]):
            s = {"html": page(pg)}
            if i == len(p["pages"]) - 1: s["src"] = p["src"]
            slides.append(s)
        slides.append({"html": last(p["region"], uri)})
        posts.append({"key": p["file_prefix"], "slides": slides})
        # Threads 單張封面：不寫「滑動看完整內容」、不顯示頁碼
        posts.append({"key": p["file_prefix"] + "_threads", "slides": [{"html": cover(p, swipe=False) + "<style>.foot span+span{display:none}</style>"}]})
        texts[p["file_prefix"]] = captions(p)
    os.makedirs(out, exist_ok=True)
    tmp = os.path.join(out, "_render.json")
    json.dump({"posts": posts}, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.check_call([sys.executable, "-I", os.path.join(here, "render_market.py"), tmp, out])
    os.remove(tmp)
    json.dump(texts, open(os.path.join(out, "texts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
