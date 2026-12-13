import json
HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>@TITLE@</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,500;1,300;1,500&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<style>
body{margin:0;background:#0B0A09}
a{color:#EDE6D8;text-decoration:none}a:hover{color:#C9A66B}
@keyframes drift{0%{transform:translateY(0) scale(1);opacity:0}15%{opacity:.9}100%{transform:translateY(-880px) scale(.3);opacity:0}}
@keyframes marq{to{transform:translateX(-50%)}}
@keyframes rise{from{transform:translateY(112%)}to{transform:none}}
@keyframes zoom{from{transform:scale(1.18)}to{transform:scale(1)}}
@keyframes beam{0%,100%{opacity:.15}50%{opacity:.55}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes fade{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
.hv{transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}.hv:hover{transform:scale(1.05)}
.ln{overflow:hidden;display:block}.ln>span{display:block;animation:rise 1.4s cubic-bezier(.2,.8,.2,1) both}
.fd{animation:fade 1.2s cubic-bezier(.2,.8,.2,1) both}
.row{transition:padding .5s,color .5s}.row:hover{padding-left:24px;color:#C9A66B}
.inp{width:100%;box-sizing:border-box;background:transparent;border:0;border-bottom:1px solid #4A4236;color:#EDE6D8;font:300 20px 'Jost',sans-serif;padding:14px 0}
</style>
</helmet>
<div style="background:#0B0A09;color:#EDE6D8;font-family:'Jost',sans-serif;font-weight:300">
'''
TAIL = '''
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
renderVals() {
const pts = [];
for (let i = 0; i < @N@; i++) {
const x = (i * 37 + 11) % 100, sz = 2 + (i * 7) % 4, d = 9 + (i * 5) % 9, dl = -((i * 3) % 14);
pts.push({ s: 'position:absolute;bottom:-10px;left:' + x + '%;width:' + sz + 'px;height:' + sz + 'px;border-radius:50%;background:#E3C48B;box-shadow:0 0 8px #C9A66B;animation:drift ' + d + 's linear ' + dl + 's infinite' });
}
return { pts };
}
}
</script>
</body>
</html>
'''
PARTS = '<sc-for list="{{pts}}" as="p" hint-placeholder-count="3"><div style="{{p.s}}"></div></sc-for>'
G = "font-family:'Cormorant Garamond',serif"
def nav(active=''):
    def l(n,h):
        c = ';color:#C9A66B' if n==active else ''
        return '<a href="%s" style="%s">%s</a>' % (h, c[1:] if c else '', n)
    return ('<div style="position:relative;max-width:1360px;margin:0 auto;padding:36px 64px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:center">'
    '<a href="Home.dc.html" style="%s;font-size:30px;letter-spacing:.3em;text-transform:uppercase;font-weight:500">[Studio]</a>'
    '<div style="display:flex;flex-wrap:wrap;gap:40px;font-size:12px;letter-spacing:.28em;text-transform:uppercase">%s%s%s<a href="Contact.dc.html" style="border:1px solid #C9A66B;padding:10px 24px;color:#C9A66B">Enquire</a></div></div>'
    % (G, l('Work','Work.dc.html'), l('Studio','Studio.dc.html'), l('Contact','Contact.dc.html')))
def foot():
    return ('<div style="border-top:1px solid #2A2520"><div style="max-width:1360px;margin:0 auto;padding:100px 64px 48px;box-sizing:border-box">'
    '<div style="%s;font-weight:300;font-size:200px;line-height:.85;letter-spacing:-.02em;color:#1E1A15;text-transform:uppercase">[Studio]</div>'
    '<div style="display:flex;flex-wrap:wrap;gap:48px;justify-content:space-between;margin-top:64px;font-size:14px;color:#8C8473;line-height:1.8">'
    '<div>[Street address]<br>[City, Country]</div><div>[email address]<br>[phone number]</div>'
    '<div style="display:flex;gap:28px"><a href="Home.dc.html" style="color:#8C8473">Instagram</a><a href="Home.dc.html" style="color:#8C8473">LinkedIn</a><a href="Home.dc.html" style="color:#8C8473">Pinterest</a></div>'
    '<div>© [Year] [Studio]</div></div></div></div>') % G
PAL = [("#6B5A44","#1B1611"),("#8C8473","#2A2520"),("#4A4236","#0F0D0B"),("#A68B5B","#2A2118"),("#3A3328","#120F0C")]
def tile(h, v, label='[Project photograph]', href=None, hov=True):
    a,b = PAL[v%5]
    shapes = [
     '<rect x="120" y="180" width="400" height="900" fill="#EDE6D8" opacity=".92"/><rect x="170" y="240" width="60" height="900" fill="#2A2118"/><rect x="290" y="240" width="60" height="900" fill="#2A2118"/><rect x="410" y="240" width="60" height="900" fill="#2A2118"/><rect x="120" y="176" width="400" height="8" fill="#C9A66B"/>',
     '<rect x="60" y="260" width="520" height="900" fill="#D8D0BF" opacity=".9"/><rect x="60" y="256" width="520" height="8" fill="#C9A66B"/><rect x="120" y="330" width="400" height="200" fill="#2A2118" opacity=".8"/>',
     '<rect x="200" y="100" width="130" height="1000" fill="#EDE6D8" opacity=".92"/><rect x="360" y="260" width="130" height="900" fill="#16120E"/><rect x="200" y="96" width="130" height="6" fill="#C9A66B"/>',
     '<polygon points="80,1100 80,320 320,160 560,320 560,1100" fill="#EDE6D8" opacity=".9"/><rect x="250" y="520" width="140" height="600" fill="#2A2118"/>',
     '<rect x="90" y="220" width="200" height="900" fill="#1B1611"/><rect x="320" y="340" width="230" height="800" fill="#C9A66B" opacity=".85"/><rect x="90" y="216" width="200" height="6" fill="#EDE6D8"/>']
    inner = '<div %s style="position:absolute;inset:0"><svg viewBox="0 0 640 760" preserveAspectRatio="xMidYMax slice" style="width:100%%;height:100%%" aria-hidden="true">%s</svg></div>' % ('class="hv"' if hov else '', shapes[v%5])
    t = ('<div style="position:relative;overflow:hidden;height:%dpx;background:linear-gradient(170deg,%s,%s)">%s'
         '<div style="position:absolute;left:20px;bottom:20px;font-size:11px;letter-spacing:.2em;text-transform:uppercase;background:#0B0A09;padding:7px 12px">%s</div></div>') % (h,a,b,inner,label)
    return t
def cap(name='[Project name]', meta='[Location] · [Year]', kind='Residential'):
    return ('<div style="display:flex;justify-content:space-between;gap:16px;margin-top:20px;align-items:baseline"><div><div style="%s;font-size:36px;line-height:1.1">%s</div><div style="font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:#8C8473;margin-top:6px">%s</div></div><div style="font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:#C9A66B">%s</div></div>') % (G,name,meta,kind)
def eyebrow(t, mb=28):
    return '<div style="font-size:12px;letter-spacing:.4em;text-transform:uppercase;color:#C9A66B;margin-bottom:%dpx">%s</div>' % (mb,t)
def cta(h2='Let us imagine <i style="color:#C9A66B">yours.</i>', label='Begin a conversation'):
    return ('<div style="position:relative;text-align:center;padding:150px 64px 130px;border-top:1px solid #2A2520;overflow:hidden">'
    '<svg viewBox="0 0 400 400" style="position:absolute;left:50%%;top:50%%;width:560px;height:560px;margin:-280px 0 0 -280px;animation:spin 60s linear infinite" aria-hidden="true"><circle cx="200" cy="200" r="190" fill="none" stroke="#2A2520"/><circle cx="200" cy="200" r="150" fill="none" stroke="#2A2520" stroke-dasharray="2 10"/></svg>'
    '%s<h2 style="position:relative;margin:28px auto 48px;%s;font-weight:300;font-size:120px;line-height:.95;max-width:900px">%s</h2>'
    '<a href="Contact.dc.html" style="position:relative;border:1px solid #C9A66B;padding:20px 52px;font-size:12px;letter-spacing:.3em;text-transform:uppercase">%s</a></div>') % (eyebrow('Commissions').replace('margin-bottom:28px','position:relative'), G, h2, label)
def marquee(txt='Residential — Hospitality — Cultural — Masterplan — Interiors — '):
    s = '<span style="padding-right:48px">%s</span>' % txt
    return '<div style="overflow:hidden;border-top:1px solid #2A2520;border-bottom:1px solid #2A2520;padding:28px 0;white-space:nowrap"><div style="display:inline-flex;animation:marq 38s linear infinite;%s;font-size:92px;font-weight:300;font-style:italic;color:#3A3328">%s%s</div></div>' % (G,s,s)
def hdr(title, sub):
    return ('<div style="max-width:1360px;margin:0 auto;padding:110px 64px 80px;box-sizing:border-box">%s<h1 style="margin:0;%s;font-weight:300;font-size:170px;line-height:.9;letter-spacing:-.025em"><span class="ln"><span>%s</span></span></h1>'
            '<p class="fd" style="margin:40px 0 0;max-width:520px;font-size:17px;line-height:1.8;color:#B9B1A2;animation-delay:.6s">%s</p></div>') % (eyebrow(sub[0]), G, title, sub[1])
def page(title, body, W, H, N=0, name=None):
    out = HEAD.replace('@TITLE@', title) + body + TAIL.replace('@W@',str(W)).replace('@H@',str(H)).replace('@N@',str(N))
    open(name,'w').write(out)

# HERO (home)
hero = ('<div style="position:relative;overflow:hidden;min-height:900px;background:radial-gradient(ellipse at 70%% 30%%,#2A2118 0%%,#0B0A09 60%%)">'
'<div style="position:absolute;left:62%%;top:0;width:3px;height:100%%;background:linear-gradient(#C9A66B,transparent);animation:beam 5s ease-in-out infinite"></div>'
'<div style="position:absolute;left:74%%;top:0;width:1px;height:100%%;background:linear-gradient(#C9A66B,transparent);animation:beam 7s ease-in-out 1s infinite"></div>'
'<svg viewBox="0 0 1360 900" preserveAspectRatio="xMaxYMax slice" style="position:absolute;inset:0;width:100%%;height:100%%" aria-hidden="true"><defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A3026"/><stop offset="1" stop-color="#120F0C"/></linearGradient></defs>'
'<g style="animation:zoom 3s cubic-bezier(.2,.8,.2,1) both;transform-origin:70%% 100%%"><rect x="780" y="200" width="300" height="700" fill="url(#g1)"/><rect x="1010" y="340" width="190" height="560" fill="#1B1611"/><rect x="700" y="470" width="110" height="430" fill="#16120E"/>'
'<g stroke="#C9A66B" stroke-opacity=".35"><line x1="830" y1="200" x2="830" y2="900"/><line x1="880" y1="200" x2="880" y2="900"/><line x1="930" y1="200" x2="930" y2="900"/><line x1="980" y1="200" x2="980" y2="900"/><line x1="1030" y1="200" x2="1030" y2="900"/></g><rect x="780" y="196" width="300" height="4" fill="#C9A66B"/></g></svg>'
+ PARTS + nav() +
'<div style="position:relative;max-width:1360px;margin:0 auto;padding:150px 64px 0;box-sizing:border-box">' + eyebrow('Architecture · Interiors · [City]',36) +
'<h1 style="margin:0;%s;font-weight:300;font-size:176px;line-height:.9;letter-spacing:-.025em;max-width:980px"><span class="ln"><span>Built to</span></span><span class="ln"><span style="animation-delay:.18s"><i style="color:#C9A66B">outlast</i> time.</span></span></h1>'
'<div style="display:flex;flex-wrap:wrap;gap:48px;align-items:center;margin-top:72px"><a href="Work.dc.html" style="border:1px solid #C9A66B;padding:20px 44px;font-size:12px;letter-spacing:.3em;text-transform:uppercase">Explore the work</a><div style="max-width:340px;font-size:15px;color:#B9B1A2">[Short positioning line: the kind of buildings you make and for whom.]</div></div></div></div>') % G

def stat(n,l): return '<div><div style="%s;font-size:84px;line-height:1">%s</div><div style="font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:#8C8473;margin-top:10px">%s</div></div>' % (G,n,l)
statement = ('<div style="max-width:1360px;margin:0 auto;padding:150px 64px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:56px;justify-content:space-between"><div style="flex:1 1 200px">%s</div>'
 '<div style="flex:3 1 560px;max-width:880px"><p style="margin:0 0 64px;%s;font-weight:300;font-size:56px;line-height:1.12;letter-spacing:-.01em">[Two or three sentences in the founder\'s voice: your philosophy, what you care about, and why clients trust you with their most important spaces.]</p>'
 '<div style="display:flex;flex-wrap:wrap;gap:64px">%s%s%s</div></div></div>') % (eyebrow('The studio'), G, stat('[00]','Years of practice'), stat('[00]','Projects built'), stat('[00]','Awards'))

feature = ('<div style="max-width:1360px;margin:0 auto;padding:40px 64px 140px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:64px"><div style="flex:1 1 620px;min-width:0">%s</div>'
 '<div style="flex:1 1 380px;display:flex;flex-direction:column;justify-content:space-between;gap:48px"><div>%s<h2 style="margin:0 0 24px;%s;font-weight:300;font-size:84px;line-height:.95">[Project<br><i>name]</i></h2><p style="margin:0 0 36px;font-size:16px;line-height:1.8;color:#B9B1A2;max-width:420px">[Two or three sentences about the project, its site and the idea that shaped it.]</p><a href="Project.dc.html" style="border-bottom:1px solid #C9A66B;padding-bottom:4px;font-size:12px;letter-spacing:.3em;text-transform:uppercase">View the project</a></div>'
 '<div>%s</div></div></div>') % (tile(760,0,'[Hero project photograph]'), eyebrow('Featured · 01'), G,
   ''.join('<a href="Project.dc.html" class="row" style="display:flex;justify-content:space-between;padding:20px 0;border-top:1px solid #2A2520;%s;font-size:32px"><span>0%d [Project]</span><span style="font-size:13px;font-family:Jost,sans-serif;color:#8C8473;letter-spacing:.2em">[YEAR]</span></a>' % (G,i) for i in (2,3,4)))

grid = ('<div style="max-width:1360px;margin:0 auto;padding:0 64px 140px;box-sizing:border-box"><div style="display:flex;flex-wrap:wrap;gap:48px">'
 '<a href="Project.dc.html" style="flex:1 1 500px;min-width:0">%s%s</a><a href="Project.dc.html" style="flex:1 1 500px;min-width:0;margin-top:120px">%s%s</a></div>'
 '<div style="margin-top:96px;text-align:center"><a href="Work.dc.html" style="border:1px solid #C9A66B;padding:20px 52px;font-size:12px;letter-spacing:.3em;text-transform:uppercase">View all projects</a></div></div>') % (tile(600,1),cap(),tile(600,3),cap(kind='Hospitality'))

def srv(n,t,d): return ('<div style="display:flex;flex-wrap:wrap;gap:24px;padding:36px 0;border-top:1px solid #2A2520;align-items:baseline"><div style="flex:0 0 72px;font-size:13px;color:#C9A66B;letter-spacing:.2em">%s</div><div style="flex:1 1 300px;%s;font-size:56px;line-height:1.05">%s</div><div style="flex:2 1 340px;color:#B9B1A2;font-size:16px;line-height:1.8">%s</div></div>') % (n,G,t,d)
services = ('<div style="background:#100E0C"><div style="max-width:1360px;margin:0 auto;padding:130px 64px;box-sizing:border-box">%s<h2 style="margin:0 0 72px;%s;font-weight:300;font-size:96px;line-height:.95">What we do</h2>%s%s%s%s<div style="border-top:1px solid #2A2520"></div></div></div>') % (eyebrow('Services'),G,srv('01','Architecture','[One line on new-build design from concept to completion.]'),srv('02','Interior design','[One line on interiors, finishes and furniture.]'),srv('03','Restoration','[One line on reworking and reviving existing buildings.]'),srv('04','Masterplanning','[One line on site strategy and feasibility.]'))

def stp(n,t,d): return '<div style="flex:1 1 240px"><div style="%s;font-style:italic;font-size:80px;line-height:1;color:#C9A66B">%s</div><div style="%s;font-size:34px;margin:16px 0 10px">%s</div><div style="font-size:15px;line-height:1.8;color:#B9B1A2">%s</div></div>' % (G,n,G,t,d)
process = ('<div style="max-width:1360px;margin:0 auto;padding:140px 64px;box-sizing:border-box">%s<h2 style="margin:0 0 72px;%s;font-weight:300;font-size:96px;line-height:.95">How we work</h2><div style="display:flex;flex-wrap:wrap;gap:48px">%s%s%s%s</div></div>') % (eyebrow('Process'),G,stp('i','Listen','[Brief, site visit, feasibility.]'),stp('ii','Imagine','[Concept, models, visualisation.]'),stp('iii','Resolve','[Planning, detailing, tender.]'),stp('iv','Build','[Site supervision to handover.]'))
quote = ('<div style="border-top:1px solid #2A2520;border-bottom:1px solid #2A2520;padding:150px 64px;text-align:center"><p style="margin:0 auto;max-width:1000px;%s;font-style:italic;font-weight:300;font-size:64px;line-height:1.15">“[A real client testimonial, one or two sentences.]”</p><div style="margin-top:36px;font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:#C9A66B">[Client name] · [Project]</div></div>') % G

home = hero + marquee() + statement + feature + grid + services + process + quote + cta() + foot()
page('Monolith Home', home, 1360, 6600, 34, 'Home.dc.html')

# WORK
chips = ''.join('<a href="Work.dc.html" style="padding:12px 28px;border:1px solid %s;font-size:12px;letter-spacing:.25em;text-transform:uppercase;%s">%s</a>' % ('#C9A66B' if i==0 else '#2A2520', 'color:#C9A66B' if i==0 else '', c) for i,c in enumerate(['All','Residential','Hospitality','Cultural','Interiors']))
cards = ''
for i in range(6):
    mt = 'margin-top:96px' if i%2 else ''
    cards += '<a href="Project.dc.html" style="flex:1 1 500px;min-width:0;%s">%s%s</a>' % (mt, tile(560, i+1), cap(kind=['Residential','Hospitality','Cultural','Interiors','Residential','Cultural'][i]))
work = nav('Work') + hdr('Selected work',('Portfolio','[One line introducing the portfolio and how the work is organised.]')) + '<div style="max-width:1360px;margin:0 auto;padding:0 64px 40px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:12px">%s</div><div style="max-width:1360px;margin:0 auto;padding:56px 64px 140px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:48px 48px">%s</div>' % (chips, cards) + cta() + foot()
page('Monolith Work', work, 1360, 5300, 0, 'Work.dc.html')

# PROJECT
def meta(k,v): return '<div style="flex:1 1 200px"><div style="font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#8C8473;margin-bottom:8px">%s</div><div style="%s;font-size:30px">%s</div></div>' % (k,G,v)
proj = ('<div style="position:relative;overflow:hidden;background:radial-gradient(ellipse at 60%% 30%%,#2A2118,#0B0A09 65%%)">' + PARTS + nav('Work') +
 '<div style="position:relative;max-width:1360px;margin:0 auto;padding:60px 64px 0;box-sizing:border-box">' + eyebrow('Residential · [Year]') + '<h1 style="margin:0;%s;font-weight:300;font-size:190px;line-height:.9;letter-spacing:-.025em"><span class="ln"><span>[Project</span></span><span class="ln"><span style="animation-delay:.18s"><i style="color:#C9A66B">name]</i></span></span></h1></div>'
 '<div style="position:relative;max-width:1360px;margin:80px auto 0;padding:0 64px;box-sizing:border-box">%s</div></div>') % (G, tile(720,0,'[Full-width hero photograph]',hov=False))
proj += ('<div style="max-width:1360px;margin:0 auto;padding:80px 64px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:40px;border-bottom:1px solid #2A2520">%s%s%s%s</div>') % (meta('Location','[City, Country]'),meta('Year','[Year]'),meta('Area','[000 m²]'),meta('Role','[Architect]'))
proj += ('<div style="max-width:1360px;margin:0 auto;padding:110px 64px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:64px"><div style="flex:1 1 240px">%s</div><div style="flex:3 1 560px;max-width:820px"><p style="margin:0 0 36px;%s;font-weight:300;font-size:46px;line-height:1.2">[The big idea behind the project in two sentences.]</p><p style="margin:0;font-size:17px;line-height:1.9;color:#B9B1A2">[Project description: the brief, the site, the materials, the challenges and how the design resolved them. Three to five sentences.]</p></div></div>') % (eyebrow('The project'),G)
proj += ('<div style="max-width:1360px;margin:0 auto;padding:0 64px 140px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:32px"><div style="flex:1 1 100%%">%s</div><div style="flex:1 1 400px;min-width:0">%s</div><div style="flex:1 1 400px;min-width:0">%s</div></div>') % (tile(680,3,'[Photograph]'), tile(560,2,'[Photograph]'), tile(560,4,'[Photograph]'))
proj += ('<a href="Work.dc.html" style="display:block;border-top:1px solid #2A2520;border-bottom:1px solid #2A2520;padding:100px 64px;text-align:center"><div style="font-size:12px;letter-spacing:.4em;text-transform:uppercase;color:#C9A66B">Next project</div><div style="%s;font-weight:300;font-size:110px;line-height:1;margin-top:20px">[Project <i>name]</i> →</div></a>') % G
proj += foot()
page('Monolith Project', proj, 1360, 5400, 22, 'Project.dc.html')

# STUDIO
def team(): return ''.join('<div style="flex:1 1 240px;min-width:0">%s<div style="%s;font-size:30px;margin-top:16px">[Name]</div><div style="font-size:12px;letter-spacing:.25em;text-transform:uppercase;color:#8C8473;margin-top:4px">[Role]</div></div>' % (tile(380,i+1,'[Portrait]',hov=False),G) for i in range(4))
def val(t,d): return '<div style="flex:1 1 280px;border-top:1px solid #C9A66B;padding-top:24px"><div style="%s;font-size:40px;margin-bottom:12px">%s</div><div style="font-size:15px;line-height:1.8;color:#B9B1A2">%s</div></div>' % (G,t,d)
def award(y,t): return '<div style="display:flex;justify-content:space-between;gap:24px;padding:24px 0;border-top:1px solid #2A2520;%s;font-size:30px"><span>%s</span><span style="font-family:Jost,sans-serif;font-size:13px;letter-spacing:.2em;color:#8C8473">%s</span></div>' % (G,t,y)
studio = (nav('Studio') + hdr('The studio',('About','[A short line on who you are and what you believe about architecture.]')) +
 '<div style="max-width:1360px;margin:0 auto;padding:0 64px 120px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:64px"><div style="flex:1 1 480px;min-width:0">%s</div><div style="flex:1 1 440px;display:flex;flex-direction:column;justify-content:center"><p style="margin:0 0 32px;%s;font-weight:300;font-size:46px;line-height:1.2">[A founder statement in two or three sentences.]</p><p style="margin:0;font-size:17px;line-height:1.9;color:#B9B1A2">[Studio story: when and why it was founded, the way you work, the clients and places you have worked with. A short paragraph.]</p></div></div>' % (tile(680,2,'[Founder portrait or studio photo]',hov=False), G) +
 '<div style="background:#100E0C"><div style="max-width:1360px;margin:0 auto;padding:120px 64px;box-sizing:border-box">%s<div style="display:flex;flex-wrap:wrap;gap:48px">%s%s%s</div></div></div>' % (eyebrow('Principles',48), val('[Principle one]','[One or two sentences.]'),val('[Principle two]','[One or two sentences.]'),val('[Principle three]','[One or two sentences.]')) +
 '<div style="max-width:1360px;margin:0 auto;padding:130px 64px;box-sizing:border-box">%s<h2 style="margin:0 0 56px;%s;font-weight:300;font-size:96px;line-height:.95">The team</h2><div style="display:flex;flex-wrap:wrap;gap:32px">%s</div></div>' % (eyebrow('People'),G,team()) +
 '<div style="max-width:1360px;margin:0 auto;padding:0 64px 140px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:64px"><div style="flex:1 1 240px">%s</div><div style="flex:3 1 560px">%s%s%s<div style="border-top:1px solid #2A2520"></div></div></div>' % (eyebrow('Recognition'),award('[YEAR]','[Award or publication]'),award('[YEAR]','[Award or publication]'),award('[YEAR]','[Award or publication]')) +
 cta() + foot())
page('Monolith Studio', studio, 1360, 5200, 0, 'Studio.dc.html')

# CONTACT
def fld(l,t='text'): return '<div style="flex:1 1 300px"><label style="display:block;font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#8C8473">%s<input class="inp" type="%s"></label></div>' % (l,t)
contact = ('<div style="position:relative;overflow:hidden;background:radial-gradient(ellipse at 80%% 20%%,#2A2118,#0B0A09 60%%)">' + PARTS + nav('Contact') +
 '<div style="position:relative;max-width:1360px;margin:0 auto;padding:100px 64px 140px;box-sizing:border-box">' + eyebrow('Commissions & enquiries') +
 '<h1 style="margin:0 0 96px;%s;font-weight:300;font-size:170px;line-height:.9;letter-spacing:-.025em"><span class="ln"><span>Let us</span></span><span class="ln"><span style="animation-delay:.18s"><i style="color:#C9A66B">talk.</i></span></span></h1>'
 '<div style="display:flex;flex-wrap:wrap;gap:80px"><form style="flex:2 1 560px;display:flex;flex-wrap:wrap;gap:40px"><div style="display:flex;flex-wrap:wrap;gap:40px;flex:1 1 100%%">%s%s</div><div style="display:flex;flex-wrap:wrap;gap:40px;flex:1 1 100%%">%s%s</div>'
 '<div style="flex:1 1 100%%"><label style="display:block;font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#8C8473">Tell us about the project<textarea class="inp" rows="4" style="resize:none"></textarea></label></div>'
 '<button type="button" style="background:transparent;border:1px solid #C9A66B;color:#EDE6D8;padding:20px 52px;font:400 12px Jost,sans-serif;letter-spacing:.3em;text-transform:uppercase;cursor:pointer">Send enquiry</button></form>'
 '<div style="flex:1 1 300px;font-size:16px;line-height:2;color:#B9B1A2"><div style="font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#C9A66B;margin-bottom:12px">Studio</div>[Street address]<br>[City, Country]<br><br><div style="font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#C9A66B;margin-bottom:12px">Contact</div>[email address]<br>[phone number]<br><br><div style="font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#C9A66B;margin-bottom:12px">Hours</div>[Mon–Fri, 9:00–18:00]</div></div></div></div>') % (G, fld('Name'),fld('Email','email'),fld('Phone','tel'),fld('Project type')) + foot()
page('Monolith Contact', contact, 1360, 2700, 30, 'Contact.dc.html')

# MOBILE
mob = ('<div style="width:390px;overflow:hidden;background:#0B0A09">'
 '<div style="position:relative;overflow:hidden;height:820px;background:radial-gradient(ellipse at 70%% 30%%,#2A2118,#0B0A09 65%%)">'
 '<div style="position:absolute;left:68%%;top:0;width:2px;height:100%%;background:linear-gradient(#C9A66B,transparent);animation:beam 5s ease-in-out infinite"></div>'
 '<svg viewBox="0 0 390 820" preserveAspectRatio="xMaxYMax slice" style="position:absolute;inset:0;width:100%%;height:100%%" aria-hidden="true"><rect x="220" y="260" width="130" height="560" fill="#2A2118"/><rect x="330" y="400" width="60" height="420" fill="#1B1611"/><rect x="220" y="256" width="130" height="4" fill="#C9A66B"/></svg>' + PARTS +
 '<div style="position:relative;padding:28px 24px;display:flex;justify-content:space-between;align-items:center"><a href="Home.dc.html" style="%s;font-size:22px;letter-spacing:.3em;text-transform:uppercase;font-weight:500">[Studio]</a><a href="Work.dc.html" aria-label="Menu" style="display:block;width:44px;height:44px;position:relative"><span style="position:absolute;left:8px;top:16px;width:28px;height:1px;background:#EDE6D8"></span><span style="position:absolute;left:8px;top:26px;width:20px;height:1px;background:#C9A66B"></span></a></div>'
 '<div style="position:relative;padding:150px 24px 0"><div style="font-size:11px;letter-spacing:.35em;text-transform:uppercase;color:#C9A66B;margin-bottom:24px">Architecture · [City]</div><h1 style="margin:0;%s;font-weight:300;font-size:92px;line-height:.9;letter-spacing:-.025em"><span class="ln"><span>Built to</span></span><span class="ln"><span style="animation-delay:.18s"><i style="color:#C9A66B">outlast</i></span></span><span class="ln"><span style="animation-delay:.3s">time.</span></span></h1>'
 '<a href="Work.dc.html" style="display:inline-block;margin-top:48px;border:1px solid #C9A66B;padding:16px 32px;font-size:11px;letter-spacing:.3em;text-transform:uppercase">Explore the work</a></div></div>'
 '<div style="overflow:hidden;border-top:1px solid #2A2520;border-bottom:1px solid #2A2520;padding:16px 0;white-space:nowrap"><div style="display:inline-flex;animation:marq 26s linear infinite;%s;font-size:52px;font-style:italic;font-weight:300;color:#3A3328"><span style="padding-right:32px">Residential — Hospitality — Cultural — </span><span style="padding-right:32px">Residential — Hospitality — Cultural — </span></div></div>'
 '<div style="padding:72px 24px 24px"><div style="font-size:11px;letter-spacing:.35em;text-transform:uppercase;color:#C9A66B;margin-bottom:16px">Featured</div><h2 style="margin:0 0 28px;%s;font-weight:300;font-size:56px;line-height:.95">[Project <i>name]</i></h2>%s%s</div>'
 '<div style="padding:24px 24px 72px">%s%s</div>'
 '<div style="border-top:1px solid #2A2520;padding:88px 24px;text-align:center"><h2 style="margin:0 0 32px;%s;font-weight:300;font-size:60px;line-height:.95">Let us imagine <i style="color:#C9A66B">yours.</i></h2><a href="Contact.dc.html" style="display:inline-block;border:1px solid #C9A66B;padding:16px 32px;font-size:11px;letter-spacing:.3em;text-transform:uppercase">Begin a conversation</a></div>'
 '<div style="border-top:1px solid #2A2520;padding:40px 24px;font-size:13px;line-height:1.8;color:#8C8473">[Street address]<br>[email address] · [phone]<br>© [Year] [Studio]</div></div>') % (G,G,G,G,tile(380,0,'[Project photograph]'),cap(),tile(380,3,'[Project photograph]'),cap(kind='Cultural'),G)
# mobile must wrap in HEAD's inner div; fine
page('Monolith Mobile', mob, 390, 3400, 20, 'Mobile.dc.html')

cj = {"v":3,"createdOnFiles":{"v":1,"at":"2026-12-06T15:30:00Z"},"title":"Architecture Studio Website - Design Direction","launch":{"view":"canvas"},"pages":[],"boards":{},"order":[],"notes":{}, "designSystems":[]}
b = {
 "Main.dc.html":(0,0,1360,4900,"v1 - basic direction (retired)",1,0),
 "A.dc.html":(1480,0,1360,2500,"Concept A - Monolith (chosen)",1,0),
 "B.dc.html":(2960,0,1360,2400,"Concept B - Aurora",1,0),
 "C.dc.html":(4440,0,1360,2500,"Concept C - Halftone",1,0),
 "Home.dc.html":(0,3000,1360,6600,"Monolith / Home",1,1),
 "Work.dc.html":(1480,3000,1360,5300,"Monolith / Work",1,1),
 "Project.dc.html":(2960,3000,1360,5400,"Monolith / Project page",1,1),
 "Studio.dc.html":(4440,3000,1360,5200,"Monolith / Studio",1,1),
 "Contact.dc.html":(5920,3000,1360,2700,"Monolith / Contact",1,1),
 "Mobile.dc.html":(7400,3000,390,3400,"Monolith / Phone home",0,1)}
for k,(x,y,w,h,t,fill,inter) in b.items():
    e={"x":x,"y":y,"w":w,"h":h,"title":t}
    if fill: e["expand"]="fill"
    if inter: e["is_interactive"]=True
    cj["boards"][k]=e; cj["order"].append(k)
cj["notes"]={"t1":{"x":0,"y":2760,"text":"Monolith - full site","kind":"title1","maxW":7800}}
json.dump(cj,open('canvas.json','w'),indent=1)
print('ok')
