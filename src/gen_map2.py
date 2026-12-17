import json,re,math,os
m=json.load(open('os.path.join(os.path.dirname(os.path.abspath(__file__)),'geo','map2.json')'))
SX,SY=m['SRC']; BX,BY=m['BTS']
rays='';grads=''
for i,(k,r) in enumerate(m['rays'].items()):
    x,y=r['p']; a=r['ang']; L=r['len']
    ca=math.cos(a)
    if abs(ca)<0.35:
        anchor='middle'; tx=x; ty=y+(-14 if math.sin(a)<0 else 24)
    else:
        anchor='start' if ca>0 else 'end'; tx=x+(12 if ca>0 else -12); ty=y+4.5
    grads+=f'<linearGradient id="g_{k}" gradientUnits="userSpaceOnUse" x1="{SX}" y1="{SY}" x2="{x}" y2="{y}"><stop offset="0" stop-color="#8ca8d9" stop-opacity=".15"/><stop offset=".5" stop-color="#8ca8d9" stop-opacity=".7"/><stop offset="1" stop-color="#d8e2f4" stop-opacity=".95"/></linearGradient>'
    dur=max(L/60,4.5)
    beg=f'{(i*0.9)%dur:.2f}s'
    rays+=f'''<g class="ray">
          <path d="{r['d']}" id="r_{k}" class="rpath" stroke="url(#g_{k})"/>
          <path d="{r['d']}" pathLength="1000" class="ctail" stroke-dasharray="70 2000" stroke-dashoffset="70"><animate attributeName="stroke-dashoffset" from="70" to="-930" dur="{dur:.1f}s" begin="{beg}" repeatCount="indefinite"/></path>
          <path d="{r['d']}" pathLength="1000" class="chead" stroke-dasharray="4 2000" stroke-dashoffset="4"><animate attributeName="stroke-dashoffset" from="4" to="-996" dur="{dur:.1f}s" begin="{beg}" repeatCount="indefinite"/></path>
          <path d="{r['d']}" class="rhit"/>
          <circle cx="{x}" cy="{y}" r="4.5" class="dring"/><circle cx="{x}" cy="{y}" r="1.6" class="ddot"/>
          <text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}">{{{{ t.dest_{k} }}}}</text>
        </g>'''
svg=f'''<svg viewBox="20 80 960 620" role="img" aria-label="{{{{ t.net_h2 }}}}" id="netsvg">
        <defs>
          {grads}
          <radialGradient id="skg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#8ca8d9" stop-opacity=".22"/><stop offset="1" stop-color="#8ca8d9" stop-opacity="0"/></radialGradient>
          <filter id="soft" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
        </defs>
        <g class="land">{m['countries']}</g>
        <circle cx="{SX}" cy="{SY}" r="110" fill="url(#skg)" pointer-events="none"/>
        <g class="rays">{rays}</g>
        <g transform="translate({SX},{SY})" class="hub" pointer-events="none">
          <circle r="7" class="hring"><animate attributeName="r" values="7;20" dur="2.6s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2.6s" repeatCount="indefinite"/></circle>
          <circle r="5.5" fill="#8ca8d9" stroke="#ffffff" stroke-width="1.6"/>
        </g>
      </svg>'''
t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tpl.html')).read()
t=re.sub(r'<svg viewBox="[^"]*" role="img".*?</svg>',lambda _:svg,t,flags=re.S)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tpl.html'),'w').write(t)
