"""Fabrique en/index.html à partir de index.html et de son dictionnaire anglais. À relancer après chaque modification : python outils/anglais.py"""
import html,json,pathlib,re
R=pathlib.Path(__file__).resolve().parent.parent
s=(R/'index.html').read_text(encoding='utf-8');U='https://romcle.github.io/'
EN=dict((json.loads(a),json.loads(b)) for a,b in re.findall(r'("(?:[^"\\\n]|\\.)*"):("(?:[^"\\\n]|\\.)*")',s[s.index('const EN={'):s.index("let LG=")]))
net=lambda t:re.sub(r'\s+',' ',html.unescape(t).strip())
i=s.rindex('<script>');page,js=s[:i],s[i:];absents=set()
def texte(m):
    t=m[1];k=net(t)
    if k in EN:return '>'+re.match(r'\s*',t)[0]+html.escape(EN[k],quote=False)+re.search(r'\s*$',t)[0]+'<'
    if re.search('[éèêàçùôî]',k):absents.add(k)
    return m[0]
def attr(m):
    k=net(m[2])
    return m[1]+html.escape(EN[k])+'"' if k in EN else m[0]
c=page.index('<body');tete,corps=page[:c],page[c:]
corps=re.sub(r'((?:aria-label|alt)=")([^"]*)"',attr,re.sub(r'>([^<>]+)<',texte,corps)).replace('aria-label="French"','aria-label="Français"')
tete=re.sub(r'(<meta (?:name="description"|property="og:(?:title|description)") content=")([^"]*)"',attr,tete)
tete=re.sub(r'<title>([^<]*)</title>',lambda m:'<title>'+EN[net(m[1])]+'</title>',tete)
def r(a,b):
    global tete
    assert tete.count(a)==1,(tete.count(a),a);tete=tete.replace(a,b)
r('<html lang="fr">','<html lang="en">');r(f'rel="canonical" href="{U}"',f'rel="canonical" href="{U}en/"');r(f'og:url" content="{U}"',f'og:url" content="{U}en/"')
r('content="fr_FR"','content="en_GB"');r('apercu-fr.png','apercu-en.png');r(f'"@type": "ProfilePage", "url": "{U}", "inLanguage": "fr"',f'"@type": "ProfilePage", "url": "{U}en/", "inLanguage": "en"')
r('Élève ingénieur en mécatronique et robotique"','Mechatronics and robotics engineering student"');r('"SeaTech, Université de Toulon"','"SeaTech, University of Toulon"');r('"Mécatronique", "Robotique"','"Mechatronics", "Robotics"')
(R/'en').mkdir(exist_ok=True);(R/'en/index.html').write_text(tete+corps+js,encoding='utf-8',newline='\n')
print('en/index.html :',len(EN),'textes ; non traduits :',absents or 'aucun')
