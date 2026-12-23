import sys; sys.path.insert(0,'.')
import dessin as D
from PIL import Image, ImageDraw
W=1170; s=1.6; P=40
y=0
def H(): pass
# hauteurs
top=60; logo_h=92*s
y_heure=top+logo_h+50
y_kpi=y_heure+150; kh=185; g=24
y_voy=y_kpi+2*kh+g+g; vh=170
y_menu=y_voy+vh+50
y_t=y_menu+60; tw=(W-2*P-3*20)/4; th=250
y_al=y_t+4*th+3*20+40; ah=1420
y_b=y_al+ah+40; bh=95
HT=int(y_b+bh+120)
img=D.fond_ville(W,HT,s); D.petits_in(img,W,HT,s)
fl=D.logo(img,P,top,s); tx=fl+22
D.texte(img,(tx,top+4),"GESTION COMMERCIALE","gras",24*s,D.BLANC,lueur=D.CYAN,s=s)
D.texte(img,(tx,top+56),"Fabrication d'article en plastique","normal",13*s,D.SOUS_TITRE)
D.texte(img,(tx,top+84),"Zone d'activité Khemisti – Bou Ismaïl,","normal",11*s,D.GRIS)
D.texte(img,(tx,top+108),"Tipaza","normal",11*s,D.GRIS)

for i,(t,c) in enumerate(D.KPI):
    kw=(W-2*P-g)/2; r,cc=divmod(i,2); x=P+cc*(kw+g); yy=y_kpi+r*(kh+g)
    D.cadre_neon(img,(x,yy,x+kw,yy+kh),c,s)
    D.texte(img,(x+24,yy+20),t,"demi",12*s,c)
D.texte(img,(P,y_menu),"MENU PRINCIPAL","gras",17*s,D.BLANC)
D.texte(img,(P+300,y_menu+6),"Touchez une tuile pour ouvrir la page","normal",11*s,D.GRIS)

for i,(k,t,ic,c) in enumerate(D.TUILES):
    r,cc=divmod(i,4); x=P+cc*(tw+20); yy=y_t+r*(th+20)
    b=(x,yy,x+tw,yy+th)
    D.cadre_neon(img,b,c,s,rayon=16,fond_alpha=175,epaisseur=1.4,lueur=0.40)
    ti=int(th*0.40); im=D.icone(ic,ti,c)
    img.alpha_composite(im,(int(x+tw/2-ti/2),int(yy+th*0.16)))
    f=15*s if len(t)<12 else 11.5*s
    D.texte(img,(x+tw/2,yy+th*0.80),t,"demi",f,D.BLANC,ancre="mm")

for i,(k,t,c) in enumerate([b for b in D.BOUTONS if b[0]=="journal"]):
    yy=y_b; b=(P,yy,W-P,yy+bh)
    D.cadre_neon(img,b,c,s,rayon=12,lueur=0.45)
    D.texte(img,((b[0]+b[2])/2,(b[1]+b[3])/2),t,"demi",14*s,D.BLANC,ancre="mm")
img.convert("RGB").save("site/fond.jpg",quality=88)
print(y_heure,y_kpi,y_voy,y_menu,y_t,y_al,y_b,HT)
img2=Image.open("site/fond.jpg"); img2.crop((40,60,187,207)).resize((180,180)).save("site/icone.png")
