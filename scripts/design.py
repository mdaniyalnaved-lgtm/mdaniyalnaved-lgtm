"""Generate the hand-designed, self-contained profile artwork. No external assets."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
BG='#0b1118'; PANEL='#101c25'; LINE='#263842'; MINT='#83ffce'; PALE='#e8f4f2'; MUTED='#a0b5bb'; PURPLE='#b5a7ff'; GOLD='#ffce89'
FONT="'DejaVu Sans',Arial,sans-serif"; MONO="'DejaVu Sans Mono',Consolas,monospace"

def t(x,y,s,size=14,color=PALE,weight=400,mono=False,extra=''):
    return f'<text x="{x}" y="{y}" font-family="{MONO if mono else FONT}" font-size="{size}" fill="{color}" font-weight="{weight}" {extra}>{escape(str(s))}</text>'

def rect(x,y,w,h,fill=PANEL,stroke='none',r=10,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'

def line(x,y,X,Y,c=LINE,extra=''):
    return f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" fill="none" {extra}/>'

def svg(w,h,title,desc,body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>
<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#263842" stroke-width=".55" opacity=".4"/></pattern><linearGradient id="panel" x2="1" y2="1"><stop stop-color="#14232d"/><stop offset="1" stop-color="#0b1118"/></linearGradient></defs>
<style> .pulse{{animation:pulse 2.7s ease-in-out infinite}} .slow{{animation:turn 32s linear infinite;transform-box:view-box;transform-origin:660px 165px}} .scan{{animation:scan 5s ease-in-out infinite}} @keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}} @keyframes turn{{to{{transform:rotate(360deg)}}}} @keyframes scan{{0%,100%{{transform:translateY(0);opacity:.1}}50%{{transform:translateY(42px);opacity:.8}}}} @media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}} </style>
{rect(.5,.5,w-1,h-1,BG,LINE,15)}{body}</svg>\n'''

def write(name,data):
    ASSETS.mkdir(exist_ok=True); (ASSETS/name).write_text(data,encoding='utf-8')

def hero():
    b=rect(1,1,898,318,'url(#grid)',r=15)
    b+=rect(16,16,868,39,'#111d25',LINE,8)
    for x,c in [(33,'#f37d87'),(48,GOLD),(63,MINT)]: b+=f'<circle cx="{x}" cy="35" r="4" fill="{c}"/>'
    b+=t(82,40,'DANIYAL.OS / PROFILE TERMINAL',12,MUTED,500,True)
    b+=f'<circle class="pulse" cx="773" cy="35" r="4" fill="{MINT}"/>'+t(785,40,'ONLINE',12,MINT,700,True)
    b+=t(33,87,'> boot --profile',14,MINT,600,True)
    b+=t(32,142,'MOHAMMAD',48,PALE,700)+t(32,198,'DANIYAL',57,MINT,700)
    b+=t(35,230,'Software engineering / AI / useful things',15,MUTED,500)
    b+=t(35,252,'Still compiling my future.',14,PALE,400,True)+rect(280,238,8,17,MINT,r=1,extra='class="pulse"')
    # Original orbital core; deliberately restrained ambient motion.
    b+='<g opacity=".95">'
    b+=f'<circle cx="660" cy="165" r="108" fill="#0f1c25" stroke="{LINE}"/><circle cx="660" cy="165" r="89" stroke="{LINE}" fill="none" stroke-dasharray="2 5"/>'
    b+='<g class="slow">'
    for radius,c,dash in [(97,MINT,'104 506'),(75,PURPLE,'80 391'),(61,'#4b8379','42 341')]:
        b+=f'<circle cx="660" cy="165" r="{radius}" fill="none" stroke="{c}" stroke-width="2.5" stroke-dasharray="{dash}"/>'
    b+=f'<circle cx="660" cy="68" r="4.5" fill="{MINT}"/><circle cx="660" cy="240" r="3.5" fill="{PURPLE}"/></g>'
    b+=f'<path d="M660 112L709 140V190L660 218L611 190V140Z" fill="#142d34" stroke="{MINT}" stroke-width="1.6"/><path d="M660 112V165L709 190M611 190L660 165L709 140M660 165V218" fill="none" stroke="#529887" opacity=".6"/>'
    b+=t(660,173,'D_',29,MINT,700,True,'text-anchor="middle"')
    for x,y,txt in [(783,115,'CORE'),(783,131,'ACTIVE'),(783,205,'MODE'),(783,221,'BUILD')]: b+=t(x,y,txt,10,MUTED,500,True)
    b+=line(757,120,778,120)+line(757,210,778,210)+'</g>'
    b+=line(17,271,884,271)
    for x,tag,c in [(33,'01 / BUILD',MINT),(256,'02 / BREAK',PURPLE),(478,'03 / DEBUG',GOLD),(700,'04 / REPEAT',MUTED)]: b+=t(x,297,tag,13,c,700,True)
    return svg(900,320,'DANIYAL.OS — Mohammad Daniyal','A mint-green terminal boot display with an animated orbital core. Software engineering, AI and useful things.',b)

def project(name,tag,desc,stack,accent,kind):
    b=rect(13,13,874,150,'url(#panel)',LINE,11)
    b+=rect(22,22,170,132,'#0a151d',LINE,8)
    if kind=='search':
        for i in range(3):
            b+=rect(38+i*9,40+i*14,78,51,'#142b35','#3b7069',4)
            b+=line(48+i*9,53+i*14,94+i*9,53+i*14,MUTED)+line(48+i*9,63+i*14,80+i*9,63+i*14,LINE)
        b+=f'<circle cx="122" cy="99" r="25" fill="#142b35" stroke="{accent}" stroke-width="3"/><path d="M139 116l17 17" stroke="{accent}" stroke-width="7" stroke-linecap="round"/>'
        b+=f'<circle class="pulse" cx="122" cy="99" r="7" fill="{accent}" opacity=".8"/>'
    elif kind=='assistant':
        b+=f'<circle cx="107" cy="88" r="34" fill="#18292e" stroke="{accent}" stroke-width="1.5" stroke-dasharray="4 5"/>'
        for x,y in [(57,53),(157,53),(57,123),(157,123)]:
            b+=line(107,88,x,y,accent,'opacity=".45"')+f'<circle class="pulse" cx="{x}" cy="{y}" r="5" fill="{accent}"/>'
        b+=rect(91,72,32,32,'#162b30',accent,5)
        b+=t(107,94,'AI',13,accent,700,True,'text-anchor="middle"')
    else:
        b+=rect(36,42,140,92,'#101f2a','#405868',5)
        b+=line(37,58,175,58,'#405868')
        for x in [44,52,60]: b+=f'<circle cx="{x}" cy="50" r="2" fill="{MUTED}"/>'
        b+=f'<path d="M46 106H63L75 84L88 115L103 74L117 96H166" fill="none" stroke="{accent}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
        b+=f'<circle class="pulse" cx="166" cy="96" r="4" fill="{accent}"/>'
    b+=t(214,45,tag,12,accent,700,True)+t(212,83,name,32,PALE,700)+t(214,109,desc,15,MUTED)
    b+=t(214,140,stack,12,accent,500,True)
    if kind != 'assistant':
        b+=f'<path d="M845 34h14v14m0-14-15 15" stroke="{accent}" fill="none" stroke-width="1.5" stroke-linecap="round"/>'
    else:
        b+=t(865,45,'WIP',11,accent,700,True,'text-anchor="end"')
    return svg(900,176,name,desc+' '+stack,b)

def stack():
    b=t(26,35,'ENVIRONMENT / LOADED MODULES',13,MINT,700,True)
    items=[('PY','Python',MINT),('JS','JavaScript',GOLD),('HT','HTML / CSS','#fca998'),('SQL','SQL',PURPLE)]
    for i,(short,name,c) in enumerate(items):
        x=24+i*217
        b+=rect(x,52,202,65,PANEL,LINE,8)+rect(x+10,63,44,43,'#1a2a35',r=6)
        b+=t(x+32,89,short,13,c,700,True,'text-anchor="middle"')+t(x+65,91,name,15,PALE,600)
    b+=t(26,145,'Exploring: local AI, full-stack systems, automation and better search.',14,MUTED)
    return svg(900,165,'Loaded modules','Python, JavaScript, HTML and CSS, SQL. Exploring local AI, full-stack systems, automation and better search.',b)

if __name__=='__main__':
    write('hero.svg',hero())
    write('recall.svg',project('Recall','MODULE / FILE INTELLIGENCE','Find files by what they contain, not what they are named.','Python  /  SQLite  /  OCR',MINT,'search'))
    write('sitedoctor.svg',project('SiteDoctor','MODULE / WEB DIAGNOSTICS','Actionable local audits for performance, SEO and accessibility.','Node.js  /  Chromium  /  Lighthouse',PURPLE,'audit'))
    write('shurai.svg',project('SHURAI','MODULE / DESKTOP ASSISTANT','An experimental assistant for local tasks and automation.','Local tools  /  File discovery  /  System info',GOLD,'assistant'))
    write('stack.svg',stack())
