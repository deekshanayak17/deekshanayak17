import sys, os
out=sys.argv[1]
os.makedirs(out+'/assets',exist_ok=True)
CW=11  # char width px at 18px mono
DUR=14.0
def clip(i,x,y,text,start,step=0.0046):
    n=len(text); kt=['0.00000']+[f'{start+k*step:.5f}' for k in range(n)]; vals=['0']+[str((k+1)*CW) for k in range(n)]
    return f'<clipPath id="c{i}"><rect x="{x}" y="{y}" width="0" height="26"><animate attributeName="width" calcMode="discrete" dur="{DUR}s" repeatCount="indefinite" keyTimes="{";".join(kt)}" values="{";".join(vals)}"/></rect></clipPath>'
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
lines=[('$','whoami',None),(None,'Deeksha Nayak  ·  AWS Cloud & DevOps',None),
       ('$','cat certification.txt',None),(None,'● AWS Certified Solutions Architect – Associate',None),
       ('$','echo $MOTTO',None),(None,'build. automate. scale. secure.',None)]
ys=[96,124,160,188,224,252]
starts=[0.04,0.10,0.24,0.43,0.55,0.64]
clips=[];texts=[]
for i,((p,t,_),y,s) in enumerate(zip(lines,ys,starts)):
    clips.append(clip(i,56,y-20,t,s))
    cls='cmd' if p else 'res'
    if p: texts.append(f'<text x="30" y="{y}" class="p">$</text>')
    texts.append(f'<text x="56" y="{y}" class="{cls}" textLength="{len(t)*CW}" lengthAdjust="spacing" clip-path="url(#c{i})">{esc(t)}</text>')
H=300
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{H}" viewBox="0 0 900 {H}" role="img" aria-label="Terminal: Deeksha Nayak, AWS Cloud and DevOps">
<style>
  text {{ font-family: 'Fira Code','JetBrains Mono','Courier New',monospace; font-size: 18px; }}
  .p {{ fill: #2dd4bf; font-weight: 700; }}
  .cmd {{ fill: #e6edf3; }}
  .res {{ fill: #a3e635; font-weight: 600; }}
  .title {{ fill: #8b949e; font-size: 13px; }}
  .big {{ fill: #2dd4bf; opacity: .10; font-size: 150px; font-weight: 700; }}
</style>
<defs>{"".join(clips)}
<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#2dd4bf"/><stop offset="1" stop-color="#38bdf8"/></linearGradient></defs>
<rect width="900" height="{H}" rx="14" fill="#0d1117"/>
<rect x="1" y="1" width="898" height="{H-2}" rx="13" fill="none" stroke="#30363d" stroke-width="2"/>
<rect x="1" y="1" width="898" height="38" rx="13" fill="#161b22"/>
<rect x="1" y="26" width="898" height="14" fill="#161b22"/>
<circle cx="26" cy="20" r="6" fill="#ff5f56"/><circle cx="48" cy="20" r="6" fill="#ffbd2e"/><circle cx="70" cy="20" r="6" fill="#27c93f"/>
<text x="450" y="25" text-anchor="middle" class="title">deeksha@cloud: ~/deekshanayak17</text>
<text x="610" y="215" class="big">&gt;_</text>
<rect x="0" y="{H-4}" width="900" height="3" fill="url(#g)" opacity=".8"/>
<rect x="808" y="96" width="14" height="14" rx="3" fill="#38bdf8"><animate attributeName="y" values="96;82;96" dur="3s" repeatCount="indefinite"/></rect>
<rect x="846" y="150" width="10" height="10" rx="2" fill="#a3e635"><animate attributeName="y" values="150;166;150" dur="2.4s" repeatCount="indefinite"/></rect>
<circle cx="760" cy="232" r="6" fill="#2dd4bf"><animate attributeName="cy" values="232;216;232" dur="2.8s" repeatCount="indefinite"/></circle>
{"".join(texts)}
<text x="30" y="284" class="p">$</text><rect x="56" y="267" width="11" height="22" fill="#2dd4bf"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" repeatCount="indefinite"/></rect>
</svg>'''
HEADER=svg

footer='''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="170" viewBox="0 0 900 170" role="img" aria-label="Thanks for stopping by">
<style>
  text { font-family: 'Fira Code','JetBrains Mono','Courier New',monospace; }
  .t { fill: #e6edf3; font-size: 22px; font-weight: 700; }
  .s { fill: #8b949e; font-size: 14px; }
  .ok { fill: #a3e635; font-size: 14px; font-weight: 600; }
</style>
<defs><linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="#2dd4bf"/><stop offset=".5" stop-color="#38bdf8"/><stop offset="1" stop-color="#a3e635"/></linearGradient></defs>
<rect width="900" height="170" rx="14" fill="#0d1117"/>
<rect x="1" y="1" width="898" height="168" rx="13" fill="none" stroke="#30363d" stroke-width="2"/>
<path d="M0 120 Q 112 95 225 120 T 450 120 T 675 120 T 900 120 V170 H0 Z" fill="url(#w)" opacity=".18">
  <animate attributeName="d" dur="6s" repeatCount="indefinite" values="M0 120 Q 112 95 225 120 T 450 120 T 675 120 T 900 120 V170 H0 Z;M0 120 Q 112 145 225 120 T 450 120 T 675 120 T 900 120 V170 H0 Z;M0 120 Q 112 95 225 120 T 450 120 T 675 120 T 900 120 V170 H0 Z"/></path>
<text x="450" y="62" text-anchor="middle" class="t">Thanks for stopping by</text>
<text x="450" y="92" text-anchor="middle" class="ok">✓ deployment successful</text>
<text x="450" y="114" text-anchor="middle" class="s">exit 0  ·  see you in the next commit</text>
</svg>'''
MAP={'#0d1117':'#ffffff','#161b22':'#f6f8fa','#30363d':'#d0d7de','#e6edf3':'#1f2328','#8b949e':'#59636e',
     '#2dd4bf':'#0d9488','#38bdf8':'#0284c7','#a3e635':'#4d7c0f'}
def light(x):
    for a,b in MAP.items(): x=x.replace(a,b)
    return x.replace('opacity: .10','opacity: .08')
for th,f in (('dark',lambda x:x),('light',light)):
    os.makedirs(f'{out}/assets/{th}',exist_ok=True)
    open(f'{out}/assets/{th}/header.svg','w').write(f(HEADER))
    open(f'{out}/assets/{th}/footer.svg','w').write(f(footer))
