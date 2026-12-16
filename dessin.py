import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont


CYAN = (56, 189, 248)
VIOLET = (167, 139, 250)
VERT = (74, 222, 128)
AMBRE = (251, 191, 36)
ROUGE = (255, 77, 77)
BLANC = (241, 245, 249)
GRIS = (148, 163, 184)
SOUS_TITRE = (203, 213, 225)
FOND_CADRE = (10, 12, 26)

TUILES = [
    ("clients", "Clients", "clients", CYAN),
    ("ventes", "Ventes", "ventes", CYAN),
    ("articles", "Articles", "articles", CYAN),
    ("impression", "Impression", "impression", CYAN),
    ("statistiques", "Statistiques", "statistiques", VIOLET),
    ("menu_tresorerie", "Trésorerie", "tresorerie", VIOLET),
    ("enveloppes", "Enveloppes", "enveloppes", VIOLET),
    ("commercial", "Commercial", "commercial", VIOLET),
    ("benefice", "Bénéfice", "benefice", VERT),
    ("bilan", "Bilan", "bilan", VERT),
    ("stock", "Production", "stock", VERT),
    ("achats", "Achats", "achats", VERT),
    ("capital", "Capital", "capital", AMBRE),
    ("inventaire", "Inventaire", "inventaire", AMBRE),
    ("tableau_bord", "Tableau de bord", "tableau_bord", AMBRE),
    ("rh", "RH", "rh", AMBRE),
]

KPI = [
    ("VENTES DU JOUR", CYAN),
    ("VENTES DU MOIS", VIOLET),
    ("ENCAISSÉ AUJOURD'HUI", VERT),
    ("CRÉDIT CLIENTS", AMBRE),
]

BOUTONS = [
    ("copie", "ENVOYER LA COPIE", CYAN),
    ("cloture", "CLÔTURE DU MOIS", VERT),
    ("journal", "JOURNAL DES OPÉRATIONS", VIOLET),
]

_POLICES = {
    "normal": ["Inter-Regular.otf", "DejaVuSans.ttf"],
    "demi": ["Inter-SemiBold.otf", "DejaVuSans-Bold.ttf"],
    "gras": ["Inter-Bold.otf", "DejaVuSans-Bold.ttf"],
}
_DOSSIERS_POLICES = ["/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/dejavu"]
_cache_polices = {}

def police(style, taille):
    cle = (style, int(taille))
    if cle not in _cache_polices:
        f = None
        for nom in _POLICES[style]:
            for dos in _DOSSIERS_POLICES:
                p = os.path.join(dos, nom)
                if os.path.exists(p):
                    f = ImageFont.truetype(p, int(taille))
                    break
            if f:
                break
        _cache_polices[cle] = f or ImageFont.load_default()
    return _cache_polices[cle]

def fond_ville(W, H, s):
    rnd = random.Random(2026)
    haut, milieu, horizon = (4, 6, 16), (10, 14, 40), (38, 18, 70)
    ciel = Image.new("RGB", (1, 256))
    for y in range(256):
        t = y / 255
        if t < 0.6:
            k = t / 0.6
            c = [int(haut[i] + (milieu[i] - haut[i]) * k) for i in range(3)]
        else:
            k = (t - 0.6) / 0.4
            c = [int(milieu[i] + (horizon[i] - milieu[i]) * k) for i in range(3)]
        ciel.putpixel((0, y), tuple(c))
    img = ciel.resize((W, H), Image.BILINEAR).convert("RGBA")
    d = ImageDraw.Draw(img)

    for _ in range(int(320 * s)):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.62)
        a = rnd.randint(60, 200)
        r = rnd.choice((0.6, 0.8, 1.1)) * s
        d.ellipse((x - r, y - r, x + r, y + r), fill=(220, 230, 255, a))

    lueur = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lueur)
    base = H * 0.80
    dl.ellipse((-W * 0.1, base - H * 0.16, W * 0.55, base + H * 0.10), fill=(190, 40, 140, 70))
    dl.ellipse((W * 0.45, base - H * 0.14, W * 1.1, base + H * 0.10), fill=(30, 140, 220, 60))
    lueur = lueur.filter(ImageFilter.GaussianBlur(90 * s))
    img = Image.alpha_composite(img, lueur)
    d = ImageDraw.Draw(img)

    def rangee(couleur, h_min, h_max, l_min, l_max, densite, couleurs_fen, decalage):
        x = -rnd.uniform(0, 40) * s
        while x < W:
            lb = rnd.uniform(l_min, l_max) * s
            hb = rnd.uniform(h_min, h_max) * H
            top = base + decalage * H - hb
            d.rectangle((x, top, x + lb, H), fill=couleur)
            if rnd.random() < 0.25:
                ax = x + lb * rnd.uniform(0.3, 0.7)
                d.line((ax, top, ax, top - rnd.uniform(15, 45) * s), fill=couleur, width=max(1, int(2 * s)))
                d.ellipse((ax - 2 * s, top - 47 * s, ax + 2 * s, top - 43 * s), fill=(255, 60, 60, 160))
            pas_x, pas_y = 9 * s, 13 * s
            fy = top + 8 * s
            while fy < H - 4 * s:
                fx = x + 5 * s
                while fx < x + lb - 7 * s:
                    if rnd.random() < densite:
                        cf = rnd.choice(couleurs_fen)
                        d.rectangle((fx, fy, fx + 3.5 * s, fy + 5 * s), fill=cf)
                    fx += pas_x
                fy += pas_y
            x += lb + rnd.uniform(0, 6) * s

    rangee((14, 18, 44, 255), 0.18, 0.42, 50, 120, 0.10,
           [(120, 150, 255, 90), (255, 210, 120, 80)], 0.0)
    rangee((6, 7, 16, 255), 0.10, 0.30, 70, 160, 0.16,
           [(255, 214, 140, 150), (120, 220, 255, 130), (255, 140, 200, 110)], 0.06)

    voile = Image.new("RGBA", (W, H), (3, 4, 12, 120))
    return Image.alpha_composite(img, voile)

def cadre_neon(img, box, couleur, s, rayon=14, fond_alpha=205, epaisseur=1.6, lueur=0.55, fond=None):
    fond = FOND_CADRE if fond is None else fond
    x0, y0, x1, y1 = box
    m = int(24 * s)
    zone = (int(x0) - m, int(y0) - m, int(x1) + m + 1, int(y1) + m + 1)
    morceau = img.crop(zone)
    ox, oy = zone[0], zone[1]
    b = (x0 - ox, y0 - oy, x1 - ox, y1 - oy)
    halo = Image.new("RGBA", morceau.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).rounded_rectangle(b, rayon * s, outline=couleur + (int(255 * lueur),),
                                           width=max(2, int(7 * s)))
    halo = halo.filter(ImageFilter.GaussianBlur(9 * s))
    morceau = Image.alpha_composite(morceau, halo)
    couche = Image.new("RGBA", morceau.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(couche)
    dc.rounded_rectangle(b, rayon * s, fill=fond + (fond_alpha,))
    dc.rounded_rectangle(b, rayon * s, outline=couleur + (255,), width=max(1, round(epaisseur * s)))
    morceau = Image.alpha_composite(morceau, couche)
    img.paste(morceau, zone[:2])

def texte(img, xy, txt, style, taille, couleur, ancre="la", lueur=None, s=1.0):
    d = ImageDraw.Draw(img)
    f = police(style, taille)
    if lueur:
        couche = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(couche).text(xy, txt, font=f, fill=lueur + (170,), anchor=ancre)
        bb = couche.getbbox()
        if bb:
            m = int(12 * s)
            zone = (max(0, bb[0] - m), max(0, bb[1] - m), min(img.width, bb[2] + m), min(img.height, bb[3] + m))
            petit = couche.crop(zone).filter(ImageFilter.GaussianBlur(6 * s))
            morceau = Image.alpha_composite(img.crop(zone), petit)
            img.paste(morceau, zone[:2])
        d = ImageDraw.Draw(img)
    d.text(xy, txt, font=f, fill=couleur, anchor=ancre)

def icone(nom, taille, couleur):
    k = 4
    T = taille * k
    im = Image.new("RGBA", (T, T), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    w = max(2, int(T * 0.055))
    c = couleur + (255,)

    def P(x, y):
        return x * T / 100, y * T / 100

    def L(*pts):
        d.line([P(*p) for p in pts], fill=c, width=w, joint="curve")

    def R(x0, y0, x1, y1, r=6):
        d.rounded_rectangle((*P(x0, y0), *P(x1, y1)), r * T / 100, outline=c, width=w)

    def C(x, y, r):
        d.ellipse((*P(x - r, y - r), *P(x + r, y + r)), outline=c, width=w)

    def A(x0, y0, x1, y1, a0, a1):
        d.arc((*P(x0, y0), *P(x1, y1)), a0, a1, fill=c, width=w)

    if nom == "clients":
        C(38, 32, 13); A(14, 50, 62, 98, 180, 360)
        C(70, 38, 10); A(56, 56, 92, 92, 200, 360)
    elif nom == "ventes":
        L((22, 10), (78, 10), (78, 88), (68, 80), (58, 88), (48, 80), (38, 88), (30, 80), (22, 88), (22, 10))
        L((34, 30), (66, 30)); L((34, 46), (66, 46)); L((34, 62), (54, 62))
    elif nom == "articles":
        L((50, 12), (86, 30), (86, 70), (50, 88), (14, 70), (14, 30), (50, 12))
        L((14, 30), (50, 48), (86, 30)); L((50, 48), (50, 88))
    elif nom == "impression":
        R(28, 10, 72, 36, 3); R(12, 36, 88, 72, 8); R(28, 58, 72, 90, 3)
        L((38, 70), (62, 70)); L((38, 80), (56, 80))
    elif nom == "statistiques":
        L((12, 12), (12, 88), (90, 88))
        R(22, 60, 34, 88, 2); R(42, 42, 54, 88, 2); R(62, 50, 74, 88, 2)
        L((24, 40), (46, 24), (64, 32), (86, 12))
    elif nom == "tresorerie":
        for y in (72, 58, 44):
            d.ellipse((*P(14, y - 9), *P(66, y + 9)), outline=c, width=w)
        L((14, 44), (14, 72)); L((66, 44), (66, 72))
        C(72, 30, 16); L((72, 22), (72, 38))
    elif nom == "enveloppes":
        R(10, 22, 90, 80, 6); L((12, 26), (50, 54), (88, 26))
    elif nom == "commercial":
        R(10, 30, 90, 84, 8); R(36, 14, 64, 30, 4); L((10, 52), (90, 52)); R(44, 46, 56, 58, 2)
    elif nom == "benefice":
        L((10, 80), (36, 52), (54, 66), (88, 24)); L((66, 22), (88, 22), (88, 44))
        L((10, 90), (90, 90))
    elif nom == "bilan":
        L((50, 10), (50, 86)); L((30, 88), (70, 88)); L((14, 26), (86, 26))
        L((14, 26), (4, 56)); L((14, 26), (24, 56)); A(4, 44, 24, 68, 0, 180)
        L((86, 26), (76, 56)); L((86, 26), (96, 56)); A(76, 44, 96, 68, 0, 180)
    elif nom == "stock":
        L((8, 40), (50, 12), (92, 40)); L((16, 36), (16, 90), (84, 90), (84, 36))
        R(28, 62, 48, 88, 2); R(52, 62, 72, 88, 2); R(40, 40, 60, 60, 2)
    elif nom == "achats":
        L((6, 16), (20, 16), (32, 66), (80, 66), (90, 30), (24, 30))
        C(38, 82, 7); C(74, 82, 7)
    elif nom == "capital":
        L((8, 34), (50, 10), (92, 34), (8, 34)); L((8, 88), (92, 88)); L((12, 80), (88, 80))
        for x in (22, 40, 60, 78):
            L((x, 42), (x, 74))
    elif nom == "inventaire":
        R(18, 14, 82, 92, 6); R(36, 8, 64, 22, 3)
        L((28, 42), (34, 48), (44, 36)); L((52, 42), (72, 42))
        L((28, 66), (34, 72), (44, 60)); L((52, 66), (72, 66))
    elif nom == "tableau_bord":
        A(8, 18, 92, 102, 180, 360); L((8, 60), (16, 60)); L((84, 60), (92, 60))
        L((50, 60), (72, 34)); C(50, 60, 6)
        L((26, 84), (74, 84))
    elif nom == "rh":
        R(8, 18, 92, 82, 8); C(32, 42, 10); A(16, 54, 48, 86, 200, 340)
        L((58, 38), (82, 38)); L((58, 52), (82, 52)); L((58, 66), (74, 66))
    return im.resize((taille, taille), Image.LANCZOS)

def logo(img, x, y, s):
    d = ImageDraw.Draw(img)
    c = 92 * s
    halo = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).rounded_rectangle((x, y, x + c, y + c), 10 * s, fill=(230, 30, 40, 120))
    halo = halo.crop((0, 0, int(x + c + 60 * s), int(y + c + 60 * s))).filter(ImageFilter.GaussianBlur(14 * s))
    img.paste(Image.alpha_composite(img.crop((0, 0, halo.width, halo.height)), halo), (0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x, y, x + c, y + c), 10 * s, fill=(214, 26, 38))
    d.text((x + c / 2, y + c / 2 + 2 * s), "iN", font=police("gras", 52 * s), fill=(255, 255, 255), anchor="mm")
    bx0, bx1 = x + c, x + c + 118 * s
    d.rectangle((bx0, y + c - 30 * s, bx1, y + c), fill=(8, 8, 10))
    d.text((bx0 + 8 * s, y + c - 15 * s), "jeTech", font=police("gras", 21 * s), fill=(255, 255, 255), anchor="lm")
    return bx1

def petits_in(img, W, H, s):
    f = police("gras", 15 * s)
    d = ImageDraw.Draw(img)
    pos = [(W * 0.36, 12 * s), (W * 0.50, 12 * s), (W * 0.64, 12 * s),
           (12 * s, H * 0.38), (12 * s, H * 0.70), (W - 12 * s, H * 0.38), (W - 12 * s, H * 0.70),
           (W * 0.30, H - 12 * s), (W * 0.50, H - 12 * s), (W * 0.70, H - 12 * s)]
    for x, y in pos:
        d.rounded_rectangle((x - 11 * s, y - 9 * s, x + 11 * s, y + 9 * s), 3 * s, outline=(214, 26, 38, 110),
                            width=max(1, int(s)))
        d.text((x, y), "iN", font=f, fill=(255, 90, 100, 120), anchor="mm")

