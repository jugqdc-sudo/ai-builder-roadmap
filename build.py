"""Builds index.html and README.md from stages.py. Run: python3 build.py"""
from html import escape as e
from stages import S
N=len(S);C=sum(len(s[2]) for s in S);R=len({a for s in S for a,_ in s[3]})
FONT="@font-face{font-family:Archivo;src:url(%s) format('woff2');font-weight:400 900;font-stretch:62%% 125%%;font-display:swap}"
def stage(i,s):
    t,out,ck,rp,pr=s
    c=''.join(f'<label><input type="checkbox" id="c{i}-{j}"><span>{e(x)}</span></label>' for j,x in enumerate(ck))
    r=''.join(f'<li><a href="https://github.com/{a}" target="_blank" rel="noopener">{e(a.split("/")[1])}</a><span>{e(d)}</span></li>' for a,d in rp)
    return f'''<section class="st" id="s{i}"><div class="n" aria-hidden="true">{i}</div><div class="h"><h2>{e(t)}</h2><p>{e(out)}</p></div>
<div class="ck">{c}</div><ul class="rp">{r}</ul>
<div class="pr"><div class="pt"><b>Paste this into your coding agent</b><button type="button" data-i="{i}">Copy</button></div><p id="p{i}">{e(pr)}</p></div></section>'''
HEAD=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Become an AI Builder in 2027</title>
<meta name="description" content="A free roadmap of {N} things to build with AI, from your first web page to a robot arm. {R} GitHub repos and a prompt to start each one.">
<meta property="og:title" content="A Complete Roadmap to Become an AI Builder in 2027"><meta property="og:description" content="{N} things to build, {R} GitHub repos, a prompt to start each one."><meta property="og:image" content="https://jugqdc-sudo.github.io/ai-builder-roadmap/assets/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/beaver.png">'''
CSS=FONT%'assets/archivo.woff2'+'''
:root{--fire:#ff5a1f;--link:#b83200;--ink:#111;--line:#d9d9d9}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:76px}
body{margin:0;background:#fff;color:var(--ink);color-scheme:light;font:17px/1.5 Archivo,system-ui,sans-serif;overflow-x:clip}
h1,h2{font-weight:850;line-height:1;margin:0;letter-spacing:-.02em;text-wrap:balance}a{color:inherit}
header{background:var(--fire);color:var(--ink);padding:clamp(20px,4vw,56px) max(5vw,18px) 0}
.in{max-width:1180px;margin:auto}.hero{display:grid;grid-template-columns:1fr 1.15fr;gap:24px;align-items:end}
.tx{padding-bottom:clamp(28px,5vw,72px)}h1{font-size:clamp(46px,7.4vw,98px);font-stretch:88%}h1 small{display:block;font-size:.36em;font-weight:600;letter-spacing:0;margin-bottom:.5em;font-stretch:100%}
.tx p{font-size:clamp(17px,1.7vw,21px);max-width:34em;margin:22px 0 26px}.go{display:inline-block;background:var(--ink);color:#fff;font-weight:750;text-decoration:none;padding:14px 22px;border-radius:4px}
.hero img{width:100%;height:auto;display:block;margin-bottom:-3%;position:relative;z-index:1}
nav{position:sticky;top:0;z-index:3;background:var(--ink);color:#fff;padding:0 max(5vw,18px)}nav .in{display:flex;align-items:center;gap:16px;min-height:56px}
nav b{white-space:nowrap;font-variant-numeric:tabular-nums}.bar{flex:1;display:flex;gap:4px}.bar a{flex:1;height:44px;display:flex;align-items:center}.bar i{display:block;width:100%;height:12px;background:linear-gradient(var(--fire),var(--fire)) no-repeat 0/var(--w,0%) 100%,#4a4a4a}
.st{max-width:1180px;margin:auto;display:grid;grid-template-columns:150px minmax(0,1fr) minmax(0,1fr);gap:8px 32px;padding:clamp(36px,5vw,68px) 0;border-bottom:2px solid var(--ink)}main{padding:0 max(5vw,18px)}
.n{font-size:clamp(90px,11vw,150px);line-height:.78;font-weight:900;font-stretch:70%;color:var(--fire);letter-spacing:-.05em;grid-row:1/4}.st.ok .n{color:var(--line)}
.h{grid-column:2/4}h2{font-size:clamp(29px,3.6vw,46px);font-stretch:90%}.h p{font-size:19px;margin:10px 0 16px;max-width:36em}
.ck label{display:flex;gap:12px;align-items:center;min-height:44px;cursor:pointer}.ck input{appearance:none;flex:none;margin:0;width:24px;height:24px;border:2px solid var(--ink);border-radius:3px;cursor:pointer}
.ck input:checked{background:var(--link) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M4 10l4 4 8-8' fill='none' stroke='%23fff' stroke-width='3'/%3E%3C/svg%3E");border-color:var(--link)}.ck input:checked+span{color:#666;text-decoration:line-through}
.rp{list-style:none;margin:0;padding:0}.rp li{padding:9px 0;border-top:1px solid var(--line)}.rp a{font-weight:750;color:var(--link);display:block;overflow-wrap:anywhere}.rp span{font-size:15px}
.pr{grid-column:2/4;background:var(--ink);color:#fff;border-radius:6px;padding:16px 20px;margin-top:20px}.pt{display:flex;justify-content:space-between;align-items:center;gap:12px}.pr p{margin:8px 0 4px;color:#e6e6e6}
button{font:700 15px Archivo,system-ui,sans-serif;min-height:44px;padding:0 18px;border:0;border-radius:4px;background:var(--fire);color:var(--ink);cursor:pointer}
:focus-visible{outline:3px solid #0a7cff;outline-offset:3px}
footer{background:var(--fire);color:var(--ink);padding:clamp(36px,5vw,72px) max(5vw,18px)}footer h2{margin-bottom:14px}footer p{max-width:44em}footer small{font-size:14px}
@media(max-width:760px){.hero{grid-template-columns:1fr;gap:0}.tx{padding-bottom:8px}.hero img{width:88%;margin-left:auto}.st{grid-template-columns:62px minmax(0,1fr);gap:8px 14px}.n{font-size:76px;grid-row:1}.h{grid-column:2}.ck,.rp,.pr{grid-column:1/3}.rp{margin-top:10px}nav b{font-size:15px}.bar{gap:2px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
JS='''{const $=q=>[...document.querySelectorAll(q)],K='buildmap',box=$('.ck input');let m={};try{m=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
const draw=()=>{let k=0;$('.st').forEach((s,i)=>{const b=[...s.querySelectorAll('input')],d=b.filter(x=>x.checked).length;s.classList.toggle('ok',d===b.length);if(d===b.length)k++;$('.bar i')[i].style.setProperty('--w',100*d/b.length+'%')});document.getElementById('k').textContent=k+' of '+$('.st').length+' built'};
box.forEach(b=>{b.checked=!!m[b.id];b.onchange=()=>{m[b.id]=b.checked;try{localStorage.setItem(K,JSON.stringify(m))}catch(e){}draw()}});draw();
$('button[data-i]').forEach(b=>b.onclick=async()=>{const p=document.getElementById('p'+b.dataset.i);try{await navigator.clipboard.writeText(p.textContent);b.textContent='Copied'}catch(e){getSelection().selectAllChildren(p);b.textContent='Selected'}setTimeout(()=>b.textContent='Copy',1600)})}'''
bar=''.join(f'<a href="#s{i}" aria-label="Stage {i}: {e(s[0])}"><i></i></a>' for i,s in enumerate(S,1))
open('index.html','w').write(f'''{HEAD}<style>{CSS}</style></head><body>
<header><div class="in hero"><div class="tx"><h1><small>A Complete Roadmap to</small>Become an AI Builder in 2027</h1><p>You learn by building. {N} projects, from your first web page to a robot arm. Each one comes with GitHub repos and a prompt to start it.</p><a class="go" href="#s1">Start building</a></div><img src="assets/beaver.png" width="1378" height="999" alt="Engraving of a beaver"></div></header>
<nav aria-label="Progress"><div class="in"><b id="k">0 of {N} built</b><div class="bar">{bar}</div></div></nav>
<main>{''.join(stage(i,s) for i,s in enumerate(S,1))}</main>
<footer><div class="in"><h2>Build one this week</h2><p>Every repo here is public on GitHub. Some coding agents and model APIs cost money, and so do the parts for the robot arm. Your progress is saved in this browser only.</p><p>Made by <a href="https://x.com/ventry089">@ventry089</a>. Not affiliated with any of the projects listed.</p><small>Beaver: Pearson Scott Foresman, public domain, via Wikimedia Commons.</small></div></footer>
<script>{JS}</script></body></html>''')

def md(i,s):
    t,out,ck,rp,pr=s
    return (f"### {i}. {t}\n\n{out}\n\n"+''.join(f"- [ ] {x}\n" for x in ck)+"\n| Repo | Why |\n|---|---|\n"
        +''.join(f"| [{a}](https://github.com/{a}) | {d} |\n" for a,d in rp)+f"\n**Paste this into your coding agent**\n\n```text\n{pr}\n```\n\n")
slug=lambda i,t:f"{i}-"+''.join(c for c in t.lower().replace(' ','-') if c.isalnum() or c=='-')
top=open('intro.md').read().replace('{N}',str(N)).replace('{R}',str(R)).replace('{TABLE}',''.join(f"| {i} | [{s[0]}](#{slug(i,s[0])}) | {s[1]} |\n" for i,s in enumerate(S,1)))
open('README.md','w').write(top.replace('{STAGES}',''.join(md(i,s) for i,s in enumerate(S,1))))
print(N,'stages',C,'checks',R,'repos')
