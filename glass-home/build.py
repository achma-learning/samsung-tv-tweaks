"""Builds GlassHome.wgt from the upstream Glass Home app plus our changes.

Usage:  pip install pillow
        python build.py <output folder>

Needs git and Python 3.8+. Edit settings.json first (city, channels, websites).
"""
import json,shutil,os,re,subprocess,sys,zipfile
if len(sys.argv)!=2: sys.exit(__doc__)
OUT=os.path.abspath(sys.argv[1]); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageDraw,ImageFont
UPSTREAM='https://github.com/victaphu/glass-home-samsung-tv'; COMMIT='f942ef3438d02c23147940268a3619a8476bff17'
if not os.path.isdir('upstream'): subprocess.run(['git','clone','-q','-c','core.autocrlf=false',UPSTREAM,'upstream'],check=True)
subprocess.run(['git','-C','upstream','-c','advice.detachedHead=false','checkout','-q',COMMIT],check=True)
S=json.load(open('settings.json',encoding='utf-8'))
A='upstream/app'
def rd(p): return open(p,encoding='utf-8').read()
def js(v): return json.dumps(v,ensure_ascii=False)
def wr(p,s): open(p,'w',encoding='utf-8',newline='\n').write(s)
def sub(s,a,b,n=1):
    assert s.count(a)>=1,('missing',a); return s.replace(a,b) if n==0 else s.replace(a,b,n)
shutil.rmtree('build',ignore_errors=True); shutil.copytree(A,'build'); B='build'
shutil.rmtree(B+'/service')
# config.xml: no service
x=rd(B+'/config.xml'); x=re.sub(r'\s*<!-- The LAN website.*?</tizen:service>','',x,flags=re.S); x=re.sub(r'\s*<!-- W3C <feature>.*?-->\s*<feature name="http://tizen.org/feature/web.service"/>','',x,flags=re.S)
assert 'tizen:service' not in x.split('-->',1)[1] and 'web.service' not in x; wr(B+'/config.xml',x)
# config.js
c=rd(B+'/js/config.js')
c=sub(c,'photoService: true','photoService: false'); c=sub(c,"locale: ''","locale: 'fr-FR'")
c=sub(c,'enabled: false,\n      place: \'\'',"enabled: true,\n      place: "+js(S['place'])); c=sub(c,'latitude: 0','latitude: '+js(S['latitude'])); c=sub(c,'longitude: 0','longitude: '+js(S['longitude'])); c=sub(c,"timezone: 'auto'",'timezone: '+js(S['timezone']))
i=c.index('    apps: ['); j=c.index('\n    ],',i)
c=c[:i]+"""    apps: [
      { key: 'tizentube', label: 'TizenTube', ids: ['xvvl3S1TT1.TizenTubeStandalone'], names: ['^youtube$', '^tizentube$'], icon: 'img/video.png' }"""+c[j:]
wr(B+'/js/config.js',c)
# local key placeholder (service removed)
wr(B+'/js/local-key.js',"window.GH_LOCAL_KEY = '';\n")
# French
w=rd(B+'/js/weather.js'); a=w.index('var CODES'); b=w.index('};',a); blk=w[a:b]
T={'Mostly sunny':'Plutôt ensoleillé','Mostly clear':'Plutôt dégagé','Partly cloudy':'Partiellement nuageux','Freezing drizzle':'Bruine verglaçante','Light drizzle':'Bruine légère','Drizzle':'Bruine','Freezing rain':'Pluie verglaçante','Light rain':'Pluie légère','Heavy rain':'Forte pluie','Light snow':'Neige légère','Heavy snow':'Forte neige','Snow showers':'Averses de neige','Heavy showers':'Fortes averses','Showers':'Averses','Thunderstorms':'Orages','Thunderstorm':'Orage','Storms with hail':'Orages avec grêle','Storms':'Orages','Sunny':'Ensoleillé','Clear':'Dégagé','Cloudy':'Nuageux','Fog':'Brouillard','Rain':'Pluie','Snow':'Neige'}
blk=re.sub(r"'([A-Z][^']*)'",lambda m:"'"+T.get(m[1],m[1])+"'",blk); w=w[:a]+blk+w[b:]; wr(B+'/js/weather.js',w)
s=rd(B+'/js/settings.js')
for a_,b_ in {"'New photo every'":"'Nouvelle photo toutes les'","'Screensaver after'":"'Écran de veille après'","'Never'":"'Jamais'","'Dim photos in the evening'":"'Assombrir les photos le soir'","'Photos match the sky'":"'Photos selon la météo'","'Dim from'":"'Assombrir de'","'Until'":"'Jusqu’à'","'Home screen'":"'Écran d’accueil'","'Temperature'":"'Température'","'Reset to the defaults'":"'Réinitialiser'","'On'":"'Oui'","'Off'":"'Non'","'st-title', 'Settings'":"'st-title', 'Paramètres'","change · Back to save and apply":"modifier · Retour pour enregistrer"}.items(): s=sub(s,a_,b_)
s=re.sub(r"function hour\(h\) \{.*?\}\n","function hour(h) { return h + ' h'; }\n",s,1); wr(B+'/js/settings.js',s)
h=rd(B+'/js/home.js'); h=sub(h,"key: 'settings', label: 'Settings'","key: 'settings', label: 'Paramètres'"); wr(B+'/js/home.js',h)
H=rd(B+'/index.html'); H=sub(H,'Weather: Open-Meteo','Météo : Open-Meteo'); H=sub(H,'lang="en"','lang="fr"'); wr(B+'/index.html',H)
# ---- our additions: big weather, calendar, Documentaires, websites, Back
w=rd(B+'/js/weather.js')
w=sub(w,"    var parts = [];\n","    var box = document.getElementById('wx-now-text');\n    box.textContent = '';\n")
w=sub(w,"if (label) parts.push(label);","if (label) box.appendChild(el('div', 'wx-cond', label));")
w=sub(w,"parts.push('H ' + deg(d.temperature_2m_max[i0]) + '  L ' + deg(d.temperature_2m_min[i0]));","box.appendChild(el('div', 'wx-range', 'Max ' + deg(d.temperature_2m_max[i0]) + '  ·  Min ' + deg(d.temperature_2m_min[i0])));")
w=sub(w,"    document.getElementById('wx-now-text').textContent = parts.join('  ·  ');\n",""); wr(B+'/js/weather.js',w)
H=rd(B+'/index.html')
H=sub(H,'  <div id="credit"></div>','  <div id="calendar" aria-hidden="true"></div>\n  <div id="credit"></div>')
H=sub(H,'  <div id="settings"','  <div id="docs" role="dialog" aria-label="Documentaires"></div>\n  <div id="settings"')
H=sub(H,'<script src="js/home.js"></script>','<script src="js/docs.js"></script>\n<script src="js/calendar.js"></script>\n<script src="js/home.js"></script>')
H=sub(H,'css/tv.css">','css/tv.css">\n<link rel="stylesheet" href="css/custom.css">'); wr(B+'/index.html',H)
for f in ('docs.js','calendar.js'): shutil.copy('src/'+f,B+'/js/'+f)
shutil.copy('src/custom.css',B+'/css/custom.css'); shutil.copytree('font',B+'/fonts')
h=rd(B+'/js/home.js')
h=sub(h,"    if (!photoService) {\n      if (GH.settings)","    list.push({ kind: 'docs', key: 'docs', label: 'Documentaires', icon: 'img/docs.png' });\n    (cfg.websites || []).forEach(function (s) { list.push({ kind: 'site', key: 'site:' + s.key, label: s.label, url: s.url, icon: s.icon }); });\n    if (!photoService) {\n      if (GH.settings)")
h=sub(h,"if (it.kind === 'app' || it.kind === 'settings') {\n      if (it.icon)","if (it.kind === 'app' || it.kind === 'settings' || it.kind === 'docs' || it.kind === 'site') {\n      if (it.icon)")
h=sub(h,"    if (it.kind === 'add') { openPanel(); return; }\n    var p;","    if (it.kind === 'add') { openPanel(); return; }\n    if (it.kind === 'docs') { GH.docs.open(); return; }\n    var p;")
h=sub(h,"else if (it.kind === 'web') p = P.openUrl","else if (it.kind === 'web' || it.kind === 'site') p = P.openUrl")
h=sub(h,"it.kind === 'add' || it.kind === 'settings') return;\n    var group","it.kind === 'add' || it.kind === 'settings' || it.kind === 'docs' || it.kind === 'site') return;\n    var group")
h=sub(h,"      return;                                   // at the top level Back does nothing","      else if (!e.repeat) GH.leave();\n      return;")
h=sub(h,"if (found.youtube) P.setYouTubeId(found.youtube.id);","if (found.tizentube) P.setYouTubeId(found.tizentube.id);")
h=sub(h,"      backdrop.start(first);","      backdrop.start(first);\n      GH.docs.init(toast);")
for a_,b_ in {"'Move left'":"'Vers la gauche'","'Move right'":"'Vers la droite'","'Cancel'":"'Annuler'","'Couldn’t open '":"'Impossible d’ouvrir '","'The browser opened without the address'":"'Le navigateur s’est ouvert sans l’adresse'"}.items(): h=sub(h,a_,b_)
h=sub(h,"focusKey = ls.get('gh.focus');","focusKey = 'app:tizentube';")   # always start on TizenTube
wr(B+'/js/home.js',h)
p=rd(B+'/js/platform.js'); p=sub(p,'YouTube is not installed','TizenTube n’est pas installé'); wr(B+'/js/platform.js',p)
# Channel badges: a coloured circle with the first letter (no third-party logos)
COL=[(37,99,235),(5,150,105),(217,119,6),(124,58,237),(219,39,119),(8,145,178)]
for i_,ch in enumerate(S['channels']):
    bi=Image.new('RGB',(168,168),COL[i_%len(COL)]); ImageDraw.Draw(bi).text((84,84),ch['name'][0],fill='white',anchor='mm',font=ImageFont.load_default(96))
    bi.save(B+'/img/ch-'+ch['key']+'.jpg',quality=90)
c=rd(B+'/js/config.js'); k=c.rindex("    inputs: []")
c=c[:k]+"    channels: "+js(S['channels'])+",\n    websites: "+js([dict(w_,icon='img/site.png') for w_ in S['websites']])+",\n"+c[k:]; wr(B+'/js/config.js',c)
si=Image.new('RGB',(960,960),(30,58,95)); d=ImageDraw.Draw(si)   # globe, for websites
for bx in ([210,210,750,750],[360,210,600,750]): d.ellipse(bx,outline='white',width=34)
d.line([210,480,750,480],fill='white',width=34); si.resize((320,320),Image.LANCZOS).save(B+'/img/site.png')
vi=Image.new('RGB',(960,960),(67,56,202)); d=ImageDraw.Draw(vi)   # plain play sign, for TizenTube
d.polygon([(360,270),(360,690),(710,480)],fill='white'); vi.resize((320,320),Image.LANCZOS).save(B+'/img/video.png')
di=Image.new('RGB',(960,960),(15,98,94)); d=ImageDraw.Draw(di)   # film strip with a play sign
d.rounded_rectangle([170,230,790,730],radius=60,fill='white')
for i in range(5):
    for y in (262,650): d.rounded_rectangle([222+i*112,y,222+i*112+66,y+48],radius=14,fill=(15,98,94))
d.polygon([(412,370),(412,590),(600,480)],fill=(15,98,94)); di.resize((320,320),Image.LANCZOS).save(B+'/img/docs.png')
# photos
m=json.loads(rd(B+'/wallpapers/manifest.json')); n=json.load(open('photos/sources.json',encoding='utf-8'))
for e in n: shutil.copy('photos/'+e['file'],B+'/wallpapers/'+e['file'])
wr(B+'/wallpapers/manifest.json',json.dumps(m+n,indent=2,ensure_ascii=False))
shutil.copytree('licences',B+'/licences')
def pack(out,files):
    os.makedirs(os.path.dirname(out),exist_ok=True)
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        for k,v in files: z.writestr(k,v,compress_type=zipfile.ZIP_STORED if k.endswith(('.mp4','.jpg')) else zipfile.ZIP_DEFLATED)
    assert zipfile.ZipFile(out).testzip() is None; print(out,os.path.getsize(out)//1024,'KB')
fs=[]
for r,_,ff in os.walk(B):
    for f in ff:
        p=os.path.join(r,f); fs.append((os.path.relpath(p,B).replace('\\','/'),open(p,'rb').read()))
pack(OUT+'/GlassHome.wgt',sorted(fs))
