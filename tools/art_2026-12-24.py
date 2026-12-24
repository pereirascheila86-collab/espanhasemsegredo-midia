import math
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


def star(x,y,r,c): 
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.42
        pts.append(f'{x+rr*math.cos(a):.1f},{y+rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{c}"/>'


def g_(x,y,s,inner,rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{inner}</g>'
def reel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")

def deslize(c): return at(780,1240,f'<span class=kick style="color:{c};font-size:26px">Deslize →</span>',240)

def E_(x,y,rx,ry,fill,st=None,w=0,rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def waves(y,c,n=3,gap=34,w=6,x0=0,x1=920):
    g=''
    for i in range(n):
        yy=y+i*gap; d=f'M{x0} {yy}'; x=x0
        while x<x1: d+=f'q23 -18 46 0t46 0'; x+=92
        g+=P(d,st=c,w=w)
    return g

def sun_(x,y,r):
    g=C(x,y,r,GOLD)
    for i in range(10):
        a=i*math.pi/5
        g+=P(f'M{x+math.cos(a)*r*1.3:.0f} {y+math.sin(a)*r*1.3:.0f}L{x+math.cos(a)*r*1.65:.0f} {y+math.sin(a)*r*1.65:.0f}',st=GOLD,w=7)
    return g
def g2(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def note_(x,y,c,s=1): return g_(x,y,s,C(0,0,12,c)+P('M12 0V-60l22 12',st=c,w=6))
def flame(x,y,s=1):
    return g_(x,y,s,P('M0 -130C34 -80 76 -48 66 18C60 62 22 84 0 84C-22 84 -60 62 -66 18C-76 -48 -22 -66 0 -130Z',TERRA,G,6)+P('M0 -78C22 -44 46 -24 40 14C36 42 14 56 0 56C-14 56 -36 42 -40 14C-46 -24 -12 -40 0 -78Z',GOLD)+P('M0 -20C12 -4 22 6 18 24C14 38 6 42 0 42C-6 42 -14 38 -18 24C-22 6 -8 -4 0 -20Z',IV))
def sheet2(bg,fg,acc,k,tt,art,tx):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,170,72,860)}
    {sv(art,80,400,920,440,'0 0 920 440')}
    {rule(872,acc)}
    {body(tx,fg,908,38,920)}
    {foot(fg)}"""
    return page(1350,bg,inner)
def lab(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)



# ===== 16/12 =====
def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def serif(x,y,t,fs,c,ls=0): return T(x,y,t,fs,c,'Lora',700,ls)
def full(art,h,y=0,w=1080): return svg(f'0 0 {w} {h}',art,w,h,f'left:0;top:{y}px')
def rr(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def swipe(c,y=1180): return at(790,y,f'<span class=kick style="color:{c};font-size:25px">Deslize →</span>',240)
def hl(t,c): return f'<span style="color:{c};font-style:italic">{t}</span>'
def E_(x,y,rx,ry,fill,st=None,w=0,rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def coin(x,y,r=44): return C(x,y,r,GOLD,G,6)+serif(x,y+r*.36,'€',r*1.05,G)
def stack(x,base,n,w=58): return ''.join(E_(x,base-i*26,w,20,GOLD,G,6) for i in range(n))


# ===== 18/12 =====

def predio(x,y,s,c,flag=True):
    g=R(-110,-260,220,260,c,8,G,8)+''.join(R(-80+(k%3)*58,-230+(k//3)*66,36,40,IV,6,G,5) for k in range(9))+R(-30,-70,60,70,G,30)+R(-130,0,260,20,GOLD,6,G,6)
    if flag: g+=P('M0 -260V-330',st=G,w=7)+P('M0 -330L62 -312L0 -292Z',TERRA,G,5)
    return rr(x,y,s,g)
# ===== 19/12 =====
def sl2(i,n,bg,fg,acc,k,tt,txt,art,band,tsz=66,h=580):
    dots=''.join(R(80+j*58,1196,46 if j==i else 30,10,acc if j==i else fg,5) for j in range(n))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,tsz,920)}{rule(tsz>60 and 990 or 960,acc)}{body(txt,fg,1020,35,920)}{foot(fg)}""")

def folder(x,y,s,c,rot=0,lab=''):
    return rr(x,y,s,P('M-90 -60H-30L-10 -80H90V70H-90Z',c,G,7)+R(-90,-44,180,114,IV,8,G,7)+P('M-60 -10H60M-60 16H60M-60 42H20',st=G,w=7,extra='opacity=".4"')+(tx(0,-18,lab,22,G,900,2) if lab else ''),rot)
def stampc(x,y,s,t,c,rot=-12):
    return rr(x,y,s,C(0,0,120,'none',c,9)+C(0,0,102,'none',c,3)+tx(0,10,t,26,c,900,1),rot)
def hourglass(x,y,s,c,rot=0):
    return rr(x,y,s,P('M-70 -110H70M-70 110H70',st=G,w=14)+P('M-56 -110C-56 -20 -8 -10 -8 0C-8 10 -56 20 -56 110H56C56 20 8 10 8 0C8 -10 56 -20 56 -110Z',IV,G,8)+P('M-40 90C-30 60 30 60 40 90Z',c)+P('M0 -6V60',st=c,w=6),rot)
def balance(x,y,s,c,rot=0):
    return rr(x,y,s,P('M0 -130V110M-60 120H60',st=IV,w=14)+P('M-150 -70H150',st=IV,w=14)+P('M-150 -70L-190 20M-150 -70L-110 20M150 -70L110 20M150 -70L190 20',st=IV,w=6)+P('M-190 20Q-150 76 -110 20Z',c,IV,6)+P('M110 20Q150 76 190 20Z',c,IV,6)+C(0,-134,16,GOLD,IV,5),rot)
def calendar(x,y,s,c,label,rot=0):
    return rr(x,y,s,R(-110,-100,220,200,IV,18,G,8)+R(-110,-100,220,56,c,18)+P('M-60 -120V-84M60 -120V-84',st=G,w=12)+tx(0,40,label,84,G,900,0))
def arrowr(x,y,c,w=140):
    return P(f'M{x} {y}H{x+w}M{x+w-26} {y-24}L{x+w} {y}L{x+w-26} {y+24}',st=c,w=11)


def TL(x,y,t,fs,c,w=800,ls=1): return T(x,y,t,fs,c,'Inter',w,ls,'start')



# ===== 21/12 =====
def slB(bg,fg,acc,k,tt,txt,art,band,tsz=70,ah=470):
    top=1210-ah
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,165,tsz,920)}{body(txt,fg,150+tsz*2+72,38,920)}
    <div class=abs style="left:0;top:{top-20}px;width:1080px;height:{ah+40}px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,ah,top)}{foot(fg)}""")


def estrelas(cx,cy,Rr,r,c):
    return ''.join(star(cx+Rr*math.cos(i*math.pi/6-math.pi/2),cy+Rr*math.sin(i*math.pi/6-math.pi/2),r,c) for i in range(12))
def chip(x,y,t,fs,bg,fg,st=GOLD,pad=26,cw=0.62):
    w=int(len(t)*fs*cw+pad*2)
    return R(x-w/2,y-fs,w,fs*2,bg,fs,st,4)+T(x,y+fs*.36,t,fs,fg,'Inter',800,1),w



import random
def torre(x,y,s,c=IV):
    g=R(-40,-120,80,120,c,4,G,6)+''.join(R(-40+k*30,-140,20,24,c,2,G,5) for k in range(3))+R(-14,-60,28,60,G,14)
    return rr(x,y,s,g)
def hemi(cx,cy,r0,dr,rows,total,sr,colfn):
    radii=[r0+i*dr for i in range(rows)]; s=sum(radii)
    counts=[round(total*r/s) for r in radii]; counts[-1]+=total-sum(counts)
    g='';idx=0
    for r,n in zip(radii,counts):
        for j in range(n):
            a=math.pi*(1-j/(n-1)); idx+=1
            g+=C(round(cx+r*math.cos(a),1),round(cy-r*math.sin(a),1),sr,colfn(idx,j,n,r))
    return g
def balance2(x,y,s,c):
    return rr(x,y,s,P('M0 -130V110M-60 120H60',st=IV,w=14))
def livro(x,y,s,c=IV,sp=GOLD,rot=0):
    g=P('M-150 -90Q-70 -110 0 -70V90Q-70 54 -150 74Z',c,G,7)+P('M150 -90Q70 -110 0 -70V90Q70 54 150 74Z',c,G,7)
    g+=''.join(P(f'M{-130+k*0} {-60+k*26}Q-70 {-76+k*26} -18 {-42+k*26}',st=G,w=5,extra='opacity=".35"') for k in range(3))
    g+=''.join(P(f'M130 {-60+k*26}Q70 {-76+k*26} 18 {-42+k*26}',st=G,w=5,extra='opacity=".35"') for k in range(3))
    g+=R(-9,-72,18,164,sp,4,G,5)
    return rr(x,y,s,g,rot)
def cadeira(x,y,s,c):
    return rr(x,y,s,R(-40,-40,80,60,c,10,G,5)+R(-46,-70,92,36,c,10,G,5))

# ===================== NOTÍCIA: XVI Legislatura =====================
def n_cover():
    g=R(0,0,1080,520,G2)+star(110,70,14,GOLD)+star(540,44,10,GOLD)+star(980,80,13,GOLD)
    pal=[IV,SAND,GOLD,TERRA]
    g+=hemi(540,478,150,30,8,350,9,lambda i,j,n,r:pal[(i*7+int(r))%4])
    g+=serif(540,404,'XVI',70,IV)+tx(540,436,'LEGISLATURA',17,GOLD,900,3)
    g+=calendar(100,150,.8,TERRA,'23')+tx(100,150-58+6,'DEZ',18,IV,900,4)
    return g
def n_2():
    rnd=random.Random(177); novos=set(rnd.sample(range(1,351),177))
    g=hemi(540,500,170,34,8,350,10,lambda i,j,n,r:GOLD if i in novos else SAND)
    g+=serif(540,446,'177',84,IV)+tx(540,478,'ESTREIAM',22,GOLD,900,5)
    g+=tx(540,555,'350 DEPUTADOS ELEITOS EM 29/11',22,IV,900,4)
    return g
def n_3():
    g=R(0,0,1080,500,G2)
    base=430; k=1.5
    g+=P(f'M60 {base}H1020',st=SAND,w=6)
    for x,v,c,nm,nm2 in [(240,186,GOLD,'ÁLVAREZ DE TOLEDO','PP'),(540,157,SAND,'ARMENGOL','PSOE'),(840,7,IV,'EM BRANCO','')]:
        h=v*k
        g+=R(x-85,base-h,170,h,c,8,G,6)+(serif(x,base-h+72,str(v),64,G) if v>100 else serif(x,base-h-18,str(v),64,IV))
        g+=tx(x,base+34,nm,21,IV,900,2)+(tx(x,base+60,nm2,19,GOLD,900,3) if nm2 else '')
    yl=base-176*k
    g+=P(f'M60 {yl}H1020',st=TERRA,w=6,extra='stroke-dasharray="14 12"')
    g+=R(670,yl-52,350,40,TERRA,20)+tx(845,yl-24,'MAIORIA ABSOLUTA: 176',21,IV,900,2)
    return g
def n_4():
    g=''
    xs=[190,540,890]
    g+=P('M290 250H440M640 250H790',st=SAND,w=7,extra='stroke-dasharray="4 14"')+P('M432 228L458 250L432 272M782 228L808 250L782 272',st=SAND,w=7)
    for x in xs: g+=C(x,250,100,IV,GOLD,7)
    g+=person(150,262,G,.8)+person(230,262,TERRA,.8)+person(190,246,G2,.95)
    g+=R(498,276,84,56,G,6,GOLD,5)+R(486,262,108,20,GOLD,5,G,5)+P('M540 210V250',st=G,w=7)+C(540,200,14,TERRA,G,5)+P('M514 210Q540 190 566 210',st=G,w=5)
    g+=R(838,282,104,48,G,4)+P('M828 282H952L890 220Z',TERRA,G,5)+''.join(R(846+k*30,288,14,36,IV,3) for k in range(3))+star(890,250,10,GOLD)
    for x,a,b in [(190,'GRUPOS','PARLAMENTARES'),(540,'PROCEDIMENTO','DE INVESTIDURA'),(890,'SESSÃO SOLENE','DE ABERTURA')]:
        g+=tx(x,400,a,24,IV,900,3)+tx(x,432,b,22,SAND,900,2)
    g+=R(330,490,420,52,TERRA,26,IV,4)+tx(540,525,'SEM DATAS CONFIRMADAS',22,IV,900,3)
    return g
def n_5():
    g=R(0,0,1080,520,TERRA)
    pal=[IV,SAND,GOLD,G]
    g+=hemi(230,360,70,20,4,60,7,lambda i,j,n,r:pal[(i*3)%4])
    g+=R(190,342,80,34,G,8,GOLD,5)
    g+=P('M330 300H400M376 276L402 300L376 324',st=IV,w=10)
    g+=livro(620,290,1.3)
    g+=C(930,190,62,G,GOLD,8)+P('M900 192L924 218L964 166',st=GOLD,w=13)
    g+=tx(930,290,'EM VIGOR',22,IV,900,3)
    g+=tx(640,460,'NORMAS APLICÁVEIS ATÉ SEREM ALTERADAS',22,SAND,900,2)
    g+=star(110,90,12,GOLD)+star(980,420,12,GOLD)
    return g
NT=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Notícia · Congresso',GOLD)}
 {title(f'Novo Congresso é constituído: {hl("começa a XVI Legislatura",GOLD)}',IV,165,66,920)}
 {body('O que aconteceu em 23/12 e o que isso muda na lei de extranjería.',IV,480,36,900)}
 <div class=abs style="left:0;top:620px;width:1080px;height:640px;background:{G2};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(n_cover(),520,670)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,6,IV,G,TERRA,'A sessão','Sessão constitutiva, em 23/12','Reuniram-se os 350 deputados eleitos em 29 de novembro. Segundo a agência EFE, 177 deles estreiam no cargo.',n_2(),G2,66),
 slB(SAND,G,TERRA,'A presidência','Presidência do Congresso','Cayetana Álvarez de Toledo (PP) foi eleita com 186 votos, na primeira votação. Francina Armengol (PSOE) teve 157, e sete deputados votaram em branco.',n_3(),G2,64,500),
 sl2(3,6,TERRA,IV,SAND,'Próximos passos','O que vem a seguir','Segundo a imprensa, seguem a formação dos grupos parlamentares, o procedimento de investidura e a sessão solene de abertura. Não há datas confirmadas.',n_4(),G,64),
 slB(IV,G,TERRA,'Extranjería','E a lei de extranjería?','As notícias consultadas não mencionam mudança nas regras de extranjería. As normas em vigor continuam aplicáveis até serem alteradas pelos trâmites legais.',n_5(),TERRA,66,520),
 closing(1350,G,IV,GOLD,'Fontes: Público e Infobae/EFE (23/12/2026).<br>Consulta em 24/12/2026.',top=.09)]

# ===================== REEL: San Millán de la Cogolla =====================
def jr(bg,acc,fg,tt,txt,art,by=470,ay=880):
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,42)+full(art,800,ay))
def cruz(x,y,s,c=GOLD): return rr(x,y,s,R(-5,-34,10,68,c)+R(-22,-16,44,10,c))
def mosteiro(x,y,s):
    g=R(-260,-130,520,130,IV,6,G,7)+P('M-280 -130H280L250 -170H-250Z',TERRA,G,7)
    g+=''.join(R(-230+k*80,-100,36,66,G,18) for k in range(6) if k!=3)
    g+=R(-60,-290,120,290,SAND,6,G,7)+P('M-70 -290H70L0 -350Z',TERRA,G,7)+cruz(0,-372,.8)
    g+=P('M-30 -230V-190Q0 -160 30 -190V-230Q0 -262 -30 -230Z',G)+R(-34,-70,68,70,G,34)
    return rr(x,y,s,g)
def cipres(x,y,s): return rr(x,y,s,P('M0 -150Q40 -60 14 0H-14Q-40 -60 0 -150Z',G,IV,5))
def c1():
    g=R(0,0,1080,800,G2)+sun_(880,130,52)+star(120,90,13,GOLD)+star(600,60,10,GOLD)
    g+=P('M0 470L180 300L330 420L520 250L720 410L900 300L1080 440V800H0Z',G,None,0,'opacity=".7"')
    g+=P('M0 600Q250 500 540 560T1080 540V800H0Z',SAND,G,7)
    g+=mosteiro(540,640,1.18)
    for x,y,s in [(110,680,1.2),(215,700,.9),(900,690,1.25),(990,700,.85)]: g+=cipres(x,y,s)
    g+=tx(540,760,'LA RIOJA',26,G,900,6)
    return g
def c2():
    g=R(0,0,1080,800,IV)+C(540,380,330,SAND,G,8)+estrelas(540,380,360,9,GOLD)
    for k in range(3):
        x=330+k*210
        g+=P(f'M{x-80} 560V340Q{x-80} 230 {x} 230Q{x+80} 230 {x+80} 340V560Z',G2,G,7)
        g+=P(f'M{x-48} 560V350Q{x-48} 276 {x} 276Q{x+48} 276 {x+48} 350V560Z',IV)
    g+=R(210,560,660,40,GOLD,6,G,6)+R(190,600,700,36,G,6)
    g+=C(540,150,92,TERRA,GOLD,8)+serif(540,178,'1997',60,IV)
    g+=R(250,670,580,70,G,35,GOLD,5)+tx(540,716,'PATRIMÔNIO MUNDIAL',30,IV,900,4)
    return g
def c3():
    g=R(0,0,1080,800,TERRA)+star(110,80,14,GOLD)+star(960,110,12,GOLD)
    g+=P('M0 800V300Q150 220 330 260Q520 120 740 200Q900 150 1080 240V800Z',SAND,G,8)
    for x,y,rx,ry in [(250,430,52,70),(640,360,46,62),(880,470,56,74)]:
        g+=E_(x,y,rx,ry,G,G2,7)+E_(x,y+14,rx*.6,ry*.6,G2)
    g+=P('M340 800V560H690V800Z',IV,G,7)+P('M330 560L515 470L700 560Z',TERRA,G,7)
    g+=P('M470 800V680Q515 630 560 680V800Z',G)+cruz(515,430,.9)
    g+=P('M690 620Q770 600 800 660V800H690Z',IV,G,7)+P('M700 680Q740 650 780 690',st=G,w=6)
    g+=rr(180,610,1.2,person(0,0,G2,1.2)+P('M-34 40Q0 80 34 40',st=IV,w=6))
    g+=C(900,180,84,G,GOLD,7)+serif(900,200,'VI',62,GOLD)+tx(900,236,'SÉCULO',17,IV,900,3)
    g+=tx(300,740,'SUSO',24,G,900,6)
    return g
def c4():
    g=R(0,0,1080,800,SAND)
    g+=rr(540,400,1,P('M-280 -330Q-290 -250 -270 -170Q-290 -60 -270 40Q-290 150 -270 250Q-280 320 -250 340Q0 360 250 340Q290 300 270 230Q290 120 270 20Q290 -90 270 -170Q285 -260 265 -330Q0 -360 -280 -330Z',IV,G,8))
    for k in range(9): g+=P(f'M300 {170+k*54}H{760-(k%3)*40}',st=G,w=6,extra='opacity=".45"')
    for k in range(4): g+=P(f'M140 {250+k*92}H280',st=TERRA,w=7)+C(124,250+k*92,7,TERRA)
    g+=R(110,170,170,50,TERRA,25)+tx(195,203,'GLOSA',22,IV,900,4)
    g+=R(300,100,430,56,G,28,GOLD,5)+tx(515,138,'CODEX AEMILIANENSIS 60',22,IV,900,2)
    g+=rr(860,560,1.2,P('M0 0L120 -240Q150 -180 80 -100Z',IV,G,6)+P('M0 0L18 -40',st=G,w=6))
    g+=rr(880,640,1,P('M-50 -40H50L60 40H-60Z',G,GOLD,6)+R(-30,-60,60,24,G2))
    g+=R(250,690,260,58,G,29,GOLD,5)+tx(380,728,'SÉC. IX E X',22,IV,900,3)
    g+=R(540,690,220,58,TERRA,29)+tx(650,728,'CASTELHANO',21,IV,900,2)+R(780,690,170,58,G2,29)+tx(865,728,'BASCO',21,IV,900,2)
    return g
CC=[
 jr(G,GOLD,IV,f'Onde o espanhol {hl("começou a ser escrito",GOLD)}','Segundo a UNESCO, os Mosteiros de San Millán, em La Rioja, são o berço da língua espanhola moderna, escrita e falada.',c1(),600,900),
 jr(IV,TERRA,G,f'Patrimônio Mundial desde {hl("1997",TERRA)}','Suso e Yuso foram inscritos pela UNESCO em 1997. A página oficial cita o valor histórico, arquitetônico e a ligação com a língua.',c2(),560,860),
 jr(TERRA,SAND,IV,f'Suso: a origem {hl("eremita",SAND)}','Por volta de meados do século VI, São Millán se estabeleceu ali, nas encostas. Hoje há uma igreja românica do século XII e cavernas de eremitas.',c3(),560,880),
 jr(SAND,TERRA,G,f'Um manuscrito com notas em {hl("castelhano",TERRA)}','O Codex Aemilianensis 60, escrito em Suso nos séculos IX e X, traz notas em castelhano e basco. Segundo a UNESCO, é o primeiro espanhol escrito conhecido.',c4(),560,900),
 closing(1920,G,IV,GOLD,'Fonte: UNESCO, Centro do Patrimônio Mundial,<br>Mosteiros de San Millán. Consulta em 24/12/2026.',logo=460,serif_sz=88,top=.17)]

# ===================== IMIGRAÇÃO: entrei como turista =====================
def aviao(x,y,s,c=IV,rot=0):
    return rr(x,y,s,P('M-120 0Q-40 -22 90 -14L130 -50L150 -48L128 -8Q170 -2 170 6Q170 14 128 18L150 62L130 64L90 24Q-40 32 -120 10Z',c,G,6)+P('M-60 -2L-10 -70H16L-6 -4M-60 16L-10 80H16L-6 18',c,G,6),rot)
def passaporte(x,y,s,c=G,rot=0):
    return rr(x,y,s,R(-80,-110,160,220,c,12,GOLD,7)+C(0,-20,34,'none',GOLD,5)+P('M-34 -20H34M0 -54V14',st=GOLD,w=4)+star(0,-20,10,GOLD)+tx(0,60,'PASSAPORTE',17,GOLD,900,3)+R(-50,84,100,6,GOLD),rot)
def mala(x,y,s,c=TERRA,rot=0):
    return rr(x,y,s,R(-90,-60,180,130,c,16,G,8)+P('M-34 -60V-90H34V-60',st=G,w=10)+R(-90,-6,180,12,G)+R(-14,-16,28,32,GOLD,5,G,4)+C(-56,34,12,GOLD,G,3)+C(52,32,12,SAND,G,3),rot)
def i_cover():
    g=R(0,0,1080,560,G2)+star(100,70,14,GOLD)+star(990,90,12,GOLD)+star(540,50,10,GOLD)
    g+=P('M80 250Q400 60 760 120',st=SAND,w=6,extra='stroke-dasharray="4 16"')+aviao(800,130,.9)
    g+=R(0,470,1080,90,G)+P('M0 470H1080',st=GOLD,w=6)
    g+=mala(330,380,1.7)+passaporte(700,350,1.5,G,6)
    g+=rr(940,420,.85,C(0,0,70,'none',TERRA,8)+C(0,0,58,'none',TERRA,3)+tx(0,-6,'ENTRADA',19,TERRA,900,2)+tx(0,22,'90 DIAS',21,TERRA,900,2),-14)
    return g
def i_2():
    g=''
    cx,cy,r=540,290,190
    for k in range(180):
        a=math.radians(-90+k*2); L=34 if k<90 else 20
        g+=P(f'M{cx+(r-L)*math.cos(a):.1f} {cy+(r-L)*math.sin(a):.1f}L{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}',st=GOLD if k<90 else SAND,w=6 if k<90 else 3,extra='' if k<90 else 'opacity=".7"')
    g+=serif(540,310,'90',120,IV)+tx(540,362,'DIAS A CADA 180',20,GOLD,900,2)
    g+=R(40,120,260,90,IV,22,GOLD,5)+tx(170,160,'ESTÂNCIA DE',20,G,900,2)+tx(170,190,'CURTA DURAÇÃO',20,TERRA,900,2)
    g+=rr(900,340,1,C(0,0,86,'none',IV,7)+cross(0,0,52)+tx(0,128,'NÃO É',20,IV,900,3)+tx(0,154,'RESIDÊNCIA',20,IV,900,3),0)
    return g
def i_3():
    g=R(0,0,1080,470,G2)
    for k in range(24):
        x=70+(k%12)*74; y=70+(k//12)*100
        g+=R(x,y,62,80,GOLD if k<24 else SAND,10,G,5)+tx(x+31,y+54,str(k+1),30,G,900,0)
    g+=tx(540,300,'24 MESES DE PERMANÊNCIA CONTÍNUA',27,IV,900,3)
    for x,t in [(210,'SOCIAL'),(540,'SOCIOLABORAL'),(870,'SOCIOFORMATIVO')]:
        g+=R(x-140,340,280,70,IV,35,GOLD,5)+tx(x,386,t,24,G,900,2)
    return g
def relogio(x,y,s,c=IV):
    return rr(x,y,s,C(0,0,70,c,G,7)+P('M0 -48V0L34 20',st=G,w=9)+C(0,0,6,G))
def capelo(x,y,s,c=G):
    return rr(x,y,s,P('M-100 0L0 -46L100 0L0 46Z',c,IV,6)+P('M-56 24V70Q0 104 56 70V24',c,IV,6)+P('M100 0V60',st=GOLD,w=6)+C(100,66,9,GOLD))
def i_4():
    g=''
    for x,tit,sub in [(190,'SOCIAL','VÍNCULOS OU RELATÓRIO'),(540,'SOCIOLABORAL','20 H SEMANAIS'),(890,'SOCIOFORMATIVO','FORMAÇÃO + RELATÓRIO')]:
        g+=R(x-150,60,300,440,G,26,SAND,6)+tx(x,456,tit,24,IV,900,2)+tx(x,486,sub,17,SAND,900,1)
    g+=person(150,250,IV,1.1)+person(240,258,GOLD,1.1)
    g+=relogio(540,230,1.5)+tx(540,130,'20H',34,GOLD,900,2)+R(480,326,120,18,GOLD,5)
    g+=capelo(880,240,1.2,IV)
    return g
def predio(x,y,s):
    g=R(-130,-110,260,110,IV,6,G,7)+P('M-150 -110H150L0 -190Z',TERRA,G,7)+''.join(R(-104+k*50,-96,26,86,SAND,3,G,4) for k in range(5))+R(-26,-60,52,60,G,26)+R(-150,0,300,20,GOLD,5,G,6)+star(0,-146,14,GOLD)
    return rr(x,y,s,g)
def laptop(x,y,s):
    return rr(x,y,s,R(-110,-80,220,140,IV,10,G,7)+R(-94,-64,188,108,G2,4)+P('M-140 60H140L120 84H-120Z',GOLD,G,6)+tx(0,-8,'MERCURIO',24,IV,900,3)+tx(0,22,'SEDE ELETRÔNICA',14,SAND,900,2))
def i_5():
    g=R(0,0,1080,470,TERRA)
    g+=predio(190,250,1.1)+tx(190,320,'OFICINA DE',18,IV,900,3)+tx(190,346,'EXTRANJERÍA',20,GOLD,900,3)
    g+=C(380,200,32,G,IV,5)+tx(380,210,'OU',22,IV,900,0)
    g+=laptop(580,200,1.1)
    g+=rr(870,170,1,R(-82,-100,164,200,IV,12,G,7)+tx(0,-40,'MODELO 790',22,G,900,1)+tx(0,-8,'CÓDIGO 052',22,TERRA,900,1)+P('M-52 28H52M-52 52H30',st=G,w=6,extra='opacity=".4"'))
    g+=calendar(870,365,.65,G,'3')+tx(870,365-72*.65+4,'MESES',13,IV,900,2)
    g+=tx(870,445,'PRAZO NAS FICHAS',16,IV,900,2)
    return g
def lupa(x,y,s,rot=0):
    return rr(x,y,s,C(0,0,64,'none',GOLD,16)+P('M46 46L110 110',st=GOLD,w=22)+P('M-30 -8H30M-30 18H20',st=IV,w=7),rot)
def i_6():
    g=R(0,0,1080,470,TERRA)
    g+=rr(300,230,1,R(-110,-150,220,300,IV,14,G,7)+''.join(P(f'M-76 {-100+k*36}H{76-(k%2)*34}',st=G,w=7,extra='opacity=".4"') for k in range(6)))
    g+=lupa(330,250,1.6,0)
    g+=rr(760,215,1.1,P('M0 -130V110M-60 120H60',st=IV,w=14)+P('M-150 -70H150',st=IV,w=14)+P('M-150 -70L-190 20M-150 -70L-110 20M150 -70L110 20M150 -70L190 20',st=IV,w=6)+P('M-190 20Q-150 76 -110 20Z',GOLD,IV,6)+P('M110 20Q150 76 190 20Z',GOLD,IV,6)+C(0,-134,16,GOLD,IV,5))
    g+=serif(900,100,'?',130,SAND)
    g+=tx(760,430,'CADA CASO É UM CASO',24,IV,900,4)
    return g
IM=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Imigração · Turista',GOLD)}
 {title(f'Entrei como turista: {hl("o que posso pedir sem sair da Espanha?",GOLD)}',IV,165,66,920)}
 {body('O que dizem as fichas oficiais do Ministerio de Inclusión.',IV,500,34,900)}
 <div class=abs style="left:0;top:650px;width:1080px;height:610px;background:{G2};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(i_cover(),560,680)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,IV,G,TERRA,'Estância','Estância não é residência','A estância de curta duração permite ficar até 90 dias em qualquer período de 180. Quem está nessa situação ainda não tem autorização de residência.',i_2(),G2,66),
 slB(SAND,G,TERRA,'Arraigo','Dois anos de permanência','As fichas 28, 29 e 30 do Ministerio pedem permanência contínua de ao menos dois anos antes do pedido. Nas fichas 28 e 30, as ausências não podem passar de 90 dias.',i_3(),G2,64,470),
 sl2(3,7,TERRA,IV,SAND,'Requisitos','O que cada ficha pede a mais','Social: vínculos familiares ou relatório de integração, mais meios econômicos. Sociolaboral: contratos de ao menos 20 horas semanais. Socioformativo: matrícula e relatório.',i_4(),G,62),
 slB(IV,G,TERRA,'Como pedir','Onde e como apresentar','O pedido é feito na Oficina de Extranjería da província. Nas fichas 28 e 29, também pela sede eletrônica. Taxa: modelo 790, código 052. As fichas preveem três meses.',i_5(),TERRA,66,470),
 slB(G,IV,GOLD,'Atenção','Seu caso precisa de análise','As fichas não tratam do modo de entrada nem de como provar o tempo de permanência. Antes de agir, consulte um advogado de extranjería sobre a sua situação.',i_6(),TERRA,66,470),
 closing(1350,SAND,G,TERRA,'Fontes: Ministerio de Inclusión (fichas 28, 29 e 30) e<br>Ministerio del Interior (estância). Consulta em 24/12/2026.',top=.09)]
async def main():
    sets={'noticia':(NT,1350),'imigracao':(IM,1350),'cultura':(CC,1920)}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,(lst,h) in sets.items():
            pg=await b.new_page(viewport={'width':1080,'height':h})
            for i,htm in enumerate(lst):
                await pg.set_content(htm); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
                await pg.screenshot(path=OUT+f'{k}-{i+1}.png')
        await b.close()
asyncio.run(main())
