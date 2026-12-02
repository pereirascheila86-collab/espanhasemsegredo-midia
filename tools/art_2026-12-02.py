import base64, asyncio, os, html, sys
from playwright.async_api import async_playwright
B=os.path.dirname(os.path.abspath(__file__))+'/../'
OUT=os.environ.get('ART_OUT',B+'saida/')+'/'; os.makedirs(OUT,exist_ok=True)
LOGO='data:image/png;base64,'+base64.b64encode(open(B+'marca/logo-espanha-sem-segredo.png','rb').read()).decode()
G='#0F3D3A'; G2='#1E5550'; GOLD='#C9A24A'; TERRA='#B8573A'; IV='#F5F1E8'; INK='#24292C'; SAND='#E9DFC9'

CSS=f'''
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;overflow:hidden;font-family:Inter,Arial,sans-serif;position:relative}}
.serif{{font-family:Lora,Georgia,serif}}
.abs{{position:absolute}}
.foot{{position:absolute;left:80px;right:80px;bottom:56px;display:flex;align-items:center;justify-content:space-between}}
.foot .l{{display:flex;align-items:center;gap:18px}}
.foot img{{width:68px;height:68px}}
.foot .n{{font-family:Lora,serif;font-style:italic;font-size:30px;letter-spacing:.12em}}
.foot .c{{font-size:26px;letter-spacing:.16em;font-weight:600}}
.kick{{font-size:28px;letter-spacing:.2em;font-weight:700;text-transform:uppercase}}
'''

def bracket(col):
    return f'<svg class=abs style="right:56px;top:56px" width="230" height="230" viewBox="0 0 230 230"><path d="M0 2H228V230" fill="none" stroke="{col}" stroke-width="3"/></svg>'

def arches(col, w=1080, n=9, op=1):
    aw=w/n; s=''
    for i in range(n):
        x=i*aw
        s+=f'<path d="M{x+aw*.12:.1f} 150 V70 C{x+aw*.12:.1f} 25 {x+aw*.88:.1f} 25 {x+aw*.88:.1f} 70 V150 Z" fill="none" stroke="{col}" stroke-width="3"/>'
    return f'<svg class=abs style="left:0;bottom:146px;opacity:{op}" width="{w}" height="96" viewBox="0 0 {w} 150" preserveAspectRatio="none">{s}</svg>'

def foot(col, n=None, tot=None):
    c=f'<span class=c style="color:{col}">{n} / {tot}</span>' if n else ''
    return f'<div class=foot><div class=l><img src="{LOGO}"><span class=n style="color:{col}">Espanha Sem Segredo</span></div>{c}</div>'

def page(h,bg,inner):
    return f'<html><head><meta charset=utf8><style>{CSS} body{{height:{h}px;background:{bg}}}</style></head><body>{inner}</body></html>'

def badge(inner,col_bg,col_fg,size=300,rot=0):
    return f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:{col_bg};color:{col_fg};display:flex;align-items:center;justify-content:center;transform:rotate({rot}deg)"><div style="width:{int(size*.62)}px;height:{int(size*.62)}px">{inner}</div></div>'

import math

def svg(vb,inner,w,h,style=''):
    return f'<svg class=abs style="{style}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
def at(x,y,h,w=920,extra=''):
    return f'<div class=abs style="left:{x}px;top:{y}px;width:{w}px;{extra}">{h}</div>'
def kick(t,c): return at(80,96,f'<span class=kick style="color:{c}">{t}</span>')

def closing(h,bg,fg,acc,srcs,logo=360,serif_sz=70,top=.12):
    y=int(h*top)
    inner=f"""{bracket(acc)}
    <div class=abs style="left:0;right:0;top:{y}px;display:flex;justify-content:center"><img src="{LOGO}" width="{logo}" height="{logo}"></div>
    <div class=abs style="left:80px;right:80px;top:{y+logo+60}px;text-align:center">
      <div class=serif style="font-size:{serif_sz}px;line-height:1.14;font-weight:700;color:{fg}">Aqui você fica por dentro de tudo sobre a Espanha</div>
      <div style="width:130px;height:5px;background:{acc};margin:44px auto 40px"></div>
      <div class=serif style="font-size:56px;font-weight:700;color:{acc}">Espanha Sem Segredo</div>
      <div style="font-size:40px;color:{fg};margin-top:26px">Siga <b>@espanhasemsegredo</b></div></div>
    <div class=abs style="left:90px;right:90px;bottom:70px;text-align:center;font-size:25px;line-height:1.5;color:{fg}">{srcs}<br>Conteúdo informativo, não é assessoria jurídica.</div>"""
    return page(h,bg,inner)


def T(x,y,t,fs,c,fam='Inter',w=700,ls=0,anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{w}" font-size="{fs}" letter-spacing="{ls}" fill="{c}">{t}</text>'
def title(t,c,y=170,sz=96,w=920): return at(80,y,f'<div class=serif style="font-size:{sz}px;line-height:1.08;font-weight:700;color:{c}">{t}</div>',w)
def body(t,c,y,sz=44,w=920,x=80): return at(x,y,f'<div style="font-size:{sz}px;line-height:1.42;color:{c}">{t}</div>',w)
def rule(y,c,x=80): return at(x,y,'',130,f'height:5px;background:{c}')


def P(d,fill='none',st=None,w=0,extra=''):
    return f'<path d="{d}" fill="{fill}" '+(f'stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" ' if st else '')+extra+'/>'
def C(x,y,r,fill,st=None,w=0): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def R(x,y,w,h,fill,rx=0,st=None,sw=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+'/>'
def person(x,y,c,s=1): return f'<g transform="translate({x} {y}) scale({s})">'+C(0,-44,26,c)+P('M-42 48C-42 -30 42 -30 42 48Z',c)+'</g>'


def sv(art,x,y,w,h,vb): return svg(vb,art,w,h,f'left:{x}px;top:{y}px')
def check(x,y,r,bg=G,fg=IV): return C(x,y,r,bg)+P(f'M{x-r*.45} {y}L{x-r*.1} {y+r*.35}L{x+r*.5} {y-r*.35}',st=fg,w=r*.22)
def cross(x,y,r,bg=TERRA,fg=IV): return C(x,y,r,bg)+P(f'M{x-r*.38} {y-r*.38}L{x+r*.38} {y+r*.38}M{x+r*.38} {y-r*.38}L{x-r*.38} {y+r*.38}',st=fg,w=r*.22)


# ===== REEL 02/12: Catedral, Alcázar e Archivo de Indias de Sevilla (UNESCO) =====
def giralda(x,y,s=1,c=SAND,l=G):
    g=R(0,120,150,560,c,0,l,6)+R(-10,90,170,40,c,0,l,6)+R(20,30,110,64,c,4,l,6)+P('M20 30Q75 -40 130 30Z',c,l,6)+R(68,-100,14,70,l)+C(75,-110,12,TERRA)
    for yy in (190,330,470):
        g+=P(f'M45 {yy+90}V{yy+20}Q75 {yy-30} 105 {yy+20}V{yy+90}Z',l)
    for xx in (30,95): g+=P(f'M{xx} 40V80Q{xx+12} 60 {xx+25} 80V40Q{xx+12} 20 {xx} 40Z',l)
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def horseshoe(x,y,w,h,fill,hole):
    return f'<path d="M{x} {y+h}V{y+h*.45}C{x} {y-h*.1} {x+w} {y-h*.1} {x+w} {y+h*.45}V{y+h}Z" fill="{fill}"/>'+f'<path d="M{x+w*.14} {y+h}V{y+h*.5}C{x+w*.14} {y+h*.05} {x+w*.86} {y+h*.05} {x+w*.86} {y+h*.5}V{y+h}Z" fill="{hole}"/>'
def cathedral(x,y,s=1,c=SAND,l=G):
    g=R(0,200,520,260,c,0,l,6)
    for i in range(7):
        xx=40+i*70
        g+=P(f'M{xx} 200V60L{xx+20} -10L{xx+40} 60V200',c,l,5)
    for xx in (110,250,390): g+=P(f'M{xx} 440V330Q{xx+30} 270 {xx+60} 330V440Z',l)
    g+=C(260,255,34,None and c or TERRA,l,5)
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def legajo(x,y,w,h,c,l=G):
    return R(x,y,w,h,c,6,l,5)+R(x+8,y+14,w-16,10,l)+R(x+8,y+h-24,w-16,8,l)
def shelves(x,y):
    g=''
    for r in range(4):
        yy=y+r*150
        g+=R(x,yy+118,780,22,TERRA,4)
        xx=x+18
        for k,(w,h,col) in enumerate([(52,100,SAND),(40,86,GOLD),(60,104,IV),(46,92,SAND),(54,98,GOLD),(40,84,IV),(58,102,SAND),(48,90,GOLD),(42,86,SAND),(56,100,IV),(50,94,GOLD),(44,88,SAND)]):
            g+=legajo(xx,yy+118-h,w,h,col); xx+=w+8
    return g
def s_cover():
    g=R(0,640,900,26,GOLD)
    g+=cathedral(40,230,.82,SAND,G)+giralda(640,250,.82,IV,G)
    g+=horseshoe(450,520,110,120,TERRA,G2)
    return g
def s_giralda():
    g=giralda(330,150,1.15,SAND,G)
    for xx,yy in [(120,380),(720,300),(150,160),(700,640)]: g+=C(xx,yy,10,GOLD)
    g+=P('M80 780H800',st=GOLD,w=12)
    return g
def s_alcazar():
    g=R(40,230,800,430,SAND,0,G,8)+R(40,200,800,50,TERRA,0,G,6)
    for i in range(4): g+=horseshoe(90+i*190,330,130,330,G,G2)
    for i in range(10): g+=P(f'M{60+i*80} 200l20 -34l20 34',TERRA,G,4)
    g+=R(0,660,880,26,GOLD)
    g+=C(440,760,0,GOLD)+P('M200 740H680',st=GOLD,w=10)
    return g
def s_archivo():
    g=shelves(50,40)
    g+=R(250,680,380,90,G,45,GOLD,6)+T(440,742,'ARQUIVO HISTÓRICO',32,IV,'Inter',800,2)
    return g
def sreel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")
RR=[
 sreel(G,GOLD,IV,title(f'Em Sevilha, três monumentos, <span style="color:{GOLD};font-style:italic">um só Patrimônio Mundial</span>',IV,240,92)+body('A Catedral, o Alcázar e o Archivo de Indias foram inscritos juntos pela UNESCO, em 1987.',IV,640,48)+sv(s_cover(),90,800,900,720,'0 0 900 720')),
 sreel(IV,TERRA,G,title(f'A Catedral e <span style="color:{TERRA};font-style:italic">a Giralda</span>',G,240,100)+body('A torre da Giralda faz parte do conjunto da Catedral de Sevilha, uma das três partes do bem inscrito.',INK,520,48)+sv(s_giralda(),100,800,880,880,'0 0 880 880')),
 sreel(SAND,TERRA,G,title(f'O Alcázar, <span style="color:{TERRA};font-style:italic">palácio real</span>',G,240,100)+body('Conjunto palaciano com arcos de ferradura e ornamentação mudéjar, também parte do bem inscrito.',INK,520,48)+sv(s_alcazar(),100,860,880,800,'0 0 880 800')),
 sreel(G2,GOLD,IV,title(f'O Archivo <span style="color:{GOLD};font-style:italic">de Indias</span>',IV,240,100)+body('Guarda documentação histórica ligada à administração espanhola nas Américas.',IV,520,48)+sv(s_archivo(),110,840,860,800,'0 0 880 800')),
 closing(1920,TERRA,IV,SAND,'Fonte: UNESCO, Centro do Patrimônio Mundial,<br>“Cathedral, Alcázar and Archivo de Indias in Seville”.<br>A conferir no site oficial antes de postar.',logo=460,serif_sz=88,top=.17)]

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        for i,htm in enumerate(RR):
            await pg.set_content(htm); await pg.wait_for_timeout(500)
            await pg.screenshot(path=OUT+f'cultura-{i+1}.png')
        await b.close()
asyncio.run(main())
