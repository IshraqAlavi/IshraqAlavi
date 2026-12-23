#!/usr/bin/env python3
"""Wraps GitHub's rendered README (body.html, from `gh api markdown`) in a local preview page."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
body = pathlib.Path(sys.argv[1]).read_text()
(root / "preview.html").write_text(f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Profile README preview</title>
<style>
:root{{color-scheme:light dark;--bg:#fff;--fg:#1f2328;--bd:#d1d9e0;--a:#0969da}}
@media(prefers-color-scheme:dark){{:root{{--bg:#0d1117;--fg:#f0f6fc;--bd:#3d444d;--a:#4493f8}}}}
:root[data-t=light]{{color-scheme:light;--bg:#fff;--fg:#1f2328;--bd:#d1d9e0;--a:#0969da}}
:root[data-t=dark]{{color-scheme:dark;--bg:#0d1117;--fg:#f0f6fc;--bd:#3d444d;--a:#4493f8}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;padding:16px}}
.bar{{max-width:896px;margin:0 auto 12px;display:flex;gap:8px;align-items:center;font-size:13px}}
.bar button{{font:inherit;padding:4px 12px;border:1px solid var(--bd);border-radius:6px;background:none;color:inherit;cursor:pointer}}
article{{max-width:846px;margin:0 auto;border:1px solid var(--bd);border-radius:6px;padding:24px}}
@media(max-width:600px){{body{{padding:8px}}article{{padding:16px}}}}
article img{{max-width:100%;height:auto}} article img[width="100%"]{{display:block}} a{{color:var(--a);text-decoration:none}} h3{{margin:24px 0 8px;font-size:20px}}
</style>
<div class="bar"><span>Local preview, nothing is published.</span><button data-s="dark">Dark</button><button data-s="light">Light</button></div>
<article>{body}</article>
<script>
document.querySelectorAll("button[data-s]").forEach(b=>b.onclick=()=>{{const s=b.dataset.s;document.documentElement.dataset.t=s;
document.querySelectorAll("article picture").forEach(p=>{{const i=p.querySelector("img");i.dataset.n||=i.getAttribute("src").replace(/-(light|dark).svg$/,"");
p.querySelectorAll("source").forEach(x=>x.remove());i.src=`${{i.dataset.n}}-${{s}}${{innerWidth<=600&&i.width>250&&i.getAttribute("width")=="100%"?"-narrow":""}}.svg`}})}});
</script>""")
