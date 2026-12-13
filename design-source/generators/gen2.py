BLUE='#2438FF'; INK='#141516'; CON='#C4C6C1'; PAPER='#ECECE8'
FONT="font-family:'Bricolage Grotesque',sans-serif"
def rail(label, dark=False):
    c = '#7C89FF' if dark else BLUE
    return ('<div style="position:absolute;left:0;top:0;bottom:0;width:64px;border-right:1px solid %s;background-image:repeating-linear-gradient(to bottom,%s 0,%s 1px,transparent 1px,transparent 12px);background-size:14px 100%%;background-repeat:no-repeat;background-position:right 0 top 0;opacity:1"></div>'
            '<div style="position:absolute;left:0;top:40px;width:64px;display:flex;justify-content:center"><div style="writing-mode:vertical-rl;transform:rotate(180deg);%s;font-size:13px;font-weight:500;letter-spacing:.08em;color:%s;white-space:nowrap">%s</div></div>') % (c,c,c,FONT,c,label)
def ticks(h=40, dark=False):
    c = '#7C89FF' if dark else BLUE
    return '<div style="height:%dpx;background-image:repeating-linear-gradient(to right,%s 0,%s 1px,transparent 1px,transparent 10px),repeating-linear-gradient(to right,%s 0,%s 2px,transparent 2px,transparent 100px);background-size:200%% 14px,200%% %dpx;background-repeat:repeat-x;background-position:0 100%%,0 100%%;animation:slide 14s linear infinite;border-bottom:1px solid %s"></div>' % (h,c,c,c,c,h,c)
def dr(d, delay=0, w=1.5, extra=''):
    return '<path class="dr" pathLength="1" d="%s" style="animation-delay:%.1fs" stroke-width="%s" %s/>' % (d, delay, w, extra)

HERO_SVG = ('<svg viewBox="0 0 760 860" style="position:absolute;right:0;top:40px;width:860px;height:860px" aria-hidden="true" fill="none" stroke="%s">'
 '<defs><pattern id="ht" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4.5" cy="4.5" r="2" fill="%s"/></pattern>'
 '<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
 '<mask id="mk"><rect x="300" y="330" width="230" height="450" fill="url(#fd)"/></mask></defs>'
 '<rect x="300" y="330" width="230" height="450" fill="url(#ht)" mask="url(#mk)" stroke="none"/>'
 '<rect x="530" y="520" width="170" height="260" fill="%s" stroke="none" class="pop"/>'
 '<rect x="140" y="330" width="330" height="120" fill="%s" stroke="none" class="pop" style="animation-delay:1.6s;opacity:.0"/>'
 + dr('M0 780 H760',0,1.5)
 + dr('M300 780 V120 H530 V780',0.3,2)
 + dr('M140 330 H470 V450 H140 Z',1.0,2)
 + ''.join(dr('M300 %d H530' % y, 0.6+i*0.1, 1) for i,y in enumerate(range(180,780,60)))
 + dr('M300 120 L530 330 M530 120 L300 330',1.4,1)
 + dr('M530 520 H700 V780',1.6,2)
 + dr('M730 120 V780 M722 120 H738 M722 780 H738 M722 330 H738',2.0,1.2)
 + dr('M140 490 H470 M140 482 V498 M470 482 V498',2.3,1.2)
 + dr('M60 120 H300 M60 330 H140 M60 780 H300',2.5,1)
 + '<g stroke="none" fill="%s" style="font:500 13px Bricolage Grotesque,sans-serif;letter-spacing:.06em" class="lbl"><text x="744" y="460" transform="rotate(90 744 460)">48.00 m</text><text x="260" y="512">12.60 m</text><text x="60" y="112">+48.00</text><text x="60" y="322">+36.00</text><text x="60" y="772">±0.00</text></g>'
 '</svg>') % (BLUE,BLUE,INK,INK,BLUE)

def row(name, lvl, kind, v):
    shapes = [
      '<rect x="620" y="60" width="220" height="400" fill="%s" opacity=".9"/><rect x="520" y="200" width="140" height="260" fill="#8D908A"/>',
      '<rect x="560" y="120" width="360" height="340" fill="%s" opacity=".9"/><rect x="600" y="160" width="280" height="40" fill="#8D908A"/>',
      '<polygon points="560,460 700,60 840,460" fill="%s" opacity=".92"/><rect x="480" y="300" width="120" height="160" fill="#8D908A"/>',
      '<rect x="500" y="260" width="460" height="200" fill="%s" opacity=".9"/><rect x="620" y="80" width="120" height="180" fill="#8D908A"/>'][v%4] % INK
    plan = ('<svg viewBox="0 0 1232 400" preserveAspectRatio="xMidYMid slice" style="position:absolute;inset:0;width:100%%;height:100%%" aria-hidden="true" fill="none" stroke="#fff" stroke-width="1.5"><defs><pattern id="g%d" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" stroke="#fff" stroke-opacity=".25"/></pattern></defs><rect width="1232" height="400" fill="url(#g%d)" stroke="none"/>'
            '<path d="M520 70 H900 V330 H520 Z M520 190 H700 V330 M700 190 H900 M610 70 V190"/><path d="M520 350 H900 M520 342 V358 M900 342 V358" stroke-width="1"/><text x="690" y="378" fill="#fff" stroke="none" style="font:500 13px Bricolage Grotesque,sans-serif">[00.0 m]</text></svg>') % (v,v)
    return ('<a href="Work.dc.html" class="prow" style="display:block;position:relative;height:400px;overflow:hidden;border-top:1px solid %s;background:%s">'
     '<svg viewBox="0 0 1232 400" preserveAspectRatio="xMidYMax slice" style="position:absolute;inset:0;width:100%%;height:100%%" aria-hidden="true">%s</svg>'
     '<div class="plan" style="position:absolute;inset:0;background:%s">%s</div>'
     '<div style="position:absolute;left:0;top:0;right:0;bottom:0;display:flex;flex-direction:column;justify-content:space-between;padding:28px 32px"><div style="display:flex;justify-content:space-between;color:%s;%s;font-size:15px;font-weight:500;letter-spacing:.04em"><span>%s</span><span>%s</span></div>'
     '<div style="%s;font-weight:800;font-size:112px;line-height:.9;letter-spacing:-.045em;color:%s;mix-blend-mode:normal">%s</div></div></a>') % (INK,'#B6B8B3',shapes,BLUE,plan,INK,FONT,lvl,kind,FONT,INK,name)

def callout(letter, title, text):
    return ('<div class="co" style="display:flex;gap:20px;padding:26px 0;border-top:1px solid #3A3B3E;align-items:flex-start"><div style="flex:0 0 40px;height:40px;border:1.5px solid #7C89FF;border-radius:50%%;display:flex;align-items:center;justify-content:center;%s;font-size:15px;font-weight:500;color:#7C89FF">%s</div>'
            '<div><div style="%s;font-size:32px;font-weight:500;letter-spacing:-.02em;line-height:1.1;color:%s">%s</div><div style="%s;font-size:16px;line-height:1.6;color:#A8AAA5;margin-top:8px;max-width:420px">%s</div></div></div>') % (FONT,letter,FONT,PAPER,title,FONT,text)

def step(i, title, text):
    off = i*92
    return ('<div class="stp" style="margin-left:%dpx;width:%dpx;box-sizing:border-box;padding:28px 32px;background:%s;color:%s;border-top:1px solid %s;animation-delay:%.1fs"><div style="%s;font-size:44px;font-weight:800;letter-spacing:-.035em;line-height:1">%s</div><div style="%s;font-size:16px;line-height:1.6;margin-top:10px;opacity:.85;max-width:380px">%s</div></div>') % (off, 520, [PAPER,'#DADBD6','#C4C6C1','#B0B2AD'][i], INK, INK, i*0.2, FONT, title, FONT, text)

html = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Monolith v2 Home</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@200..800&display=swap" rel="stylesheet">
<style>
body{margin:0;background:#C4C6C1}
a{color:#141516;text-decoration:none}a:hover{color:#2438FF}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes rise{from{transform:translateY(105%)}to{transform:none}}
@keyframes rise2{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
@keyframes drift{0%{transform:translateY(0);opacity:0}15%{opacity:1}100%{transform:translateY(-820px);opacity:0}}
@keyframes slide{to{background-position:200px 100%,200px 100%}}
@keyframes pop{from{opacity:0}to{opacity:.92}}
.dr{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 2.4s cubic-bezier(.5,.1,.2,1) forwards}
.pop{animation:pop 1.2s ease 1.8s both}.lbl{animation:pop 1s ease 2.6s both}
.ln{overflow:hidden;display:block}.ln>span{display:block;animation:rise 1.2s cubic-bezier(.2,.8,.2,1) both}
.stp{animation:rise2 1s cubic-bezier(.2,.8,.2,1) both}
.plan{clip-path:inset(0 100% 0 0);transition:clip-path .8s cubic-bezier(.7,0,.2,1)}.prow:hover .plan{clip-path:inset(0 0 0 0)}
.co{transition:padding-left .4s}.co:hover{padding-left:16px}
</style>
</helmet>
<div style="background:#C4C6C1;color:#141516;font-family:'Bricolage Grotesque',sans-serif;font-weight:300">

<!-- ROOF -->
<div style="position:relative;overflow:hidden;height:960px;background:#C4C6C1">
@RAIL_ROOF@
@PARTS@
@HERO_SVG@
<div style="position:absolute;left:64px;right:0;top:0;padding:32px 56px;display:flex;justify-content:space-between;align-items:center;box-sizing:border-box">
<a href="Home2.dc.html" style="@FONT@;font-weight:800;font-size:26px;letter-spacing:-.04em">[studio]</a>
<div style="display:flex;gap:36px;align-items:center;@FONT@;font-size:16px;font-weight:500"><a href="Work2.dc.html">Built</a><a href="Home2.dc.html">Practice</a><a href="Home2.dc.html">Contact</a><a href="Home2.dc.html" style="background:#2438FF;color:#fff;padding:14px 22px">Bring us a site ↘</a></div></div>
<div style="position:absolute;left:120px;top:230px;width:960px">
<h1 style="margin:0;@FONT@;font-weight:800;font-size:196px;line-height:.86;letter-spacing:-.06em;color:#141516"><span class="ln"><span>we draw</span></span><span class="ln"><span style="animation-delay:.14s">what will</span></span><span class="ln"><span style="animation-delay:.28s">outlast us.</span></span></h1></div>
<div style="position:absolute;left:120px;bottom:64px;width:420px;@FONT@;font-size:19px;line-height:1.5;font-weight:400;animation:rise2 1.2s ease 1.2s both">[Short positioning line: the kind of buildings you design, for whom, and where.]</div>
</div>

@TICKS@

<!-- LEVEL +36 : PRACTICE -->
<div style="position:relative;background:#141516;color:#ECECE8;overflow:hidden">
@RAIL_36@
<div style="padding:140px 64px 140px 184px;display:flex;flex-wrap:wrap;gap:80px">
<div style="flex:3 1 640px;max-width:800px">
<p style="margin:0;@FONT@;font-size:60px;line-height:1.08;letter-spacing:-.035em;font-weight:300">[Two or three sentences in the founder's voice about why this studio exists and what it will not compromise on.]</p>
<svg viewBox="0 0 520 28" style="width:520px;height:28px;margin-top:28px" fill="none" stroke="#7C89FF" stroke-width="1.5" aria-hidden="true"><path d="M2 14 H518 M2 4 V24 M518 4 V24"/></svg>
</div>
<div style="flex:1 1 340px;padding-top:12px">
<div style="@FONT@;font-size:15px;font-weight:500;color:#7C89FF;margin-bottom:20px">Project data</div>
@SPEC@
</div></div></div>

<!-- LEVEL +24 : BUILT -->
<div style="position:relative;background:#C4C6C1">
@RAIL_24@
<div style="padding:110px 0 0 64px">
<div style="padding:0 32px 56px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:24px"><h2 style="margin:0;@FONT@;font-weight:800;font-size:150px;line-height:.85;letter-spacing:-.06em">built</h2><div style="@FONT@;font-size:17px;max-width:360px;line-height:1.5;font-weight:400">Hover a building to see its plan. [One line about how the portfolio is organised.]</div></div>
@ROWS@
<div style="border-top:1px solid #141516;padding:40px 32px 100px"><a href="Work2.dc.html" style="@FONT@;font-size:30px;font-weight:500;letter-spacing:-.02em">All buildings →</a></div>
</div></div>

<!-- LEVEL +12 : CAPABILITIES -->
<div style="position:relative;background:#141516;color:#ECECE8;overflow:hidden">
@RAIL_12@
<div style="padding:130px 64px 130px 184px;display:flex;flex-wrap:wrap;gap:72px;align-items:center">
<svg viewBox="0 0 560 640" style="flex:1 1 480px;max-width:560px;height:auto" fill="none" stroke="#7C89FF" stroke-width="1.5" aria-hidden="true">
<defs><pattern id="ht2" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1.6" fill="#7C89FF"/></pattern></defs>
<path d="M40 600 H520 M110 600 V120 H450 V600 M110 220 H450 M110 330 H450 M110 440 H450 M110 520 H450 M250 120 V600"/>
<rect x="110" y="440" width="140" height="160" fill="url(#ht2)" stroke="none"/><path d="M450 330 H520 V600" /><path d="M110 330 L40 330 V600"/>
<g fill="#141516" stroke="#7C89FF"><circle cx="110" cy="170" r="16"/><circle cx="450" cy="275" r="16"/><circle cx="180" cy="385" r="16"/><circle cx="350" cy="560" r="16"/></g>
<g fill="#7C89FF" stroke="none" style="font:500 14px Bricolage Grotesque,sans-serif" text-anchor="middle"><text x="110" y="175">A</text><text x="450" y="280">B</text><text x="180" y="390">C</text><text x="350" y="565">D</text></g></svg>
<div style="flex:1 1 440px">
<div style="@FONT@;font-weight:800;font-size:96px;letter-spacing:-.05em;line-height:.9;margin-bottom:40px">what we do</div>
@CALLOUTS@
<div style="border-top:1px solid #3A3B3E"></div></div></div></div>

<!-- LEVEL +0 : STAIRS -->
<div style="position:relative;background:#C4C6C1;overflow:hidden">
@RAIL_0@
<div style="padding:120px 64px 130px 184px">
<div style="@FONT@;font-weight:800;font-size:96px;letter-spacing:-.05em;line-height:.9;margin-bottom:64px">from site to keys</div>
@STEPS@
</div></div>

<!-- NOTE -->
<div style="position:relative;background:#ECECE8;padding:110px 64px 110px 184px;border-top:1px solid #141516">
@RAIL_NOTE@
<div style="max-width:900px;border:1.5px solid #141516;padding:36px 40px;position:relative">
<div style="position:absolute;top:-14px;left:28px;background:#ECECE8;padding:0 12px;@FONT@;font-size:14px;font-weight:500;color:#2438FF">Client note</div>
<p style="margin:0;@FONT@;font-size:46px;line-height:1.1;letter-spacing:-.03em;font-weight:400">[A real client testimonial, one or two sentences, in the client's own words.]</p>
<div style="@FONT@;font-size:15px;margin-top:20px;font-weight:500">[Client name], [Project]</div></div></div>

<!-- FOUNDATION -->
<div style="position:relative;background:#2438FF;color:#fff;overflow:hidden">
@RAIL_F@
<div style="position:absolute;left:0;right:0;bottom:0;height:420px;background-image:radial-gradient(#fff 2.4px,transparent 2.8px);background-size:20px 20px;opacity:.28;-webkit-mask-image:linear-gradient(to top,#000,transparent);mask-image:linear-gradient(to top,#000,transparent)"></div>
<div style="position:relative;padding:140px 64px 100px 184px">
<h2 style="margin:0;@FONT@;font-weight:800;font-size:230px;line-height:.82;letter-spacing:-.065em">bring<br>us the plot.</h2>
<div style="display:flex;flex-wrap:wrap;gap:40px;align-items:center;margin-top:72px"><a href="Home2.dc.html" style="background:#fff;color:#2438FF;@FONT@;font-size:22px;font-weight:600;padding:22px 34px">hello@[studio].com ↘</a><div style="@FONT@;font-size:18px;line-height:1.5;font-weight:400;max-width:360px">[Street address, City, Country]<br>[phone number]<br>Instagram · LinkedIn · Pinterest</div></div>
</div></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1360,"height":6500}}'>
class Component extends DCLogic {
renderVals() {
const pts = [];
for (let i = 0; i < 26; i++) {
const x = 40 + ((i * 37 + 11) % 60), sz = 3 + (i * 5) % 4, d = 10 + (i * 5) % 9, dl = -((i * 3) % 14);
pts.push({ s: 'position:absolute;bottom:-10px;left:' + x + '%;width:' + sz + 'px;height:' + sz + 'px;background:' + (i % 3 ? '#2438FF' : '#141516') + ';animation:drift ' + d + 's linear ' + dl + 's infinite' });
}
return { pts };
}
}
</script>
</body>
</html>
'''
spec = ''.join('<div style="display:flex;align-items:baseline;gap:12px;padding:14px 0;border-top:1px solid #3A3B3E;%s;font-size:18px"><span>%s</span><span style="flex:1;border-bottom:1px dotted #5A5C60;transform:translateY(-4px)"></span><span style="font-weight:500">%s</span></div>' % (FONT,a,b) for a,b in [('Founded','[year]'),('Buildings completed','[number]'),('Studio','[city]'),('Awards','[number]')])
rows = row('[Project name]','+24.00','Residential',0) + row('[Project name]','+18.00','Hospitality',1) + row('[Project name]','+12.00','Cultural',2) + row('[Project name]','+06.00','Commercial',3)
callouts = callout('A','Architecture','[One line on new buildings, concept to completion.]') + callout('B','Interiors','[One line on interiors, finishes and furniture.]') + callout('C','Restoration','[One line on reviving existing buildings.]') + callout('D','Masterplanning','[One line on site strategy and feasibility.]')
steps = step(0,'Walk the site','[Brief, survey and feasibility.]') + step(1,'Draw','[Concept, models and visualisation.]') + step(2,'Resolve','[Planning, detailing and tender.]') + step(3,'Build','[Supervision through to handover.]')
for k,v in {'@RAIL_ROOF@':rail('+48.00  ROOF'),'@RAIL_36@':rail('+36.00  PRACTICE',True),'@RAIL_24@':rail('+24.00  BUILT'),'@RAIL_12@':rail('+12.00  SERVICES',True),'@RAIL_0@':rail('±0.00  GROUND'),'@RAIL_NOTE@':rail('NOTE'),'@RAIL_F@':rail('−3.00  FOUNDATION',True),'@HERO_SVG@':HERO_SVG,'@PARTS@':'<sc-for list="{{pts}}" as="p" hint-placeholder-count="3"><div style="{{p.s}}"></div></sc-for>','@TICKS@':ticks(40),'@SPEC@':spec,'@ROWS@':rows,'@CALLOUTS@':callouts,'@STEPS@':steps,'@FONT@':FONT}.items():
    html = html.replace(k,v)
open('Home2.dc.html','w').write(html)
import json
cj=json.load(open('canvas.json')) if __import__('os').path.exists('canvas.json') else None
print(len(html), html.count('<div')-html.count('</div>'), html.count('<svg')-html.count('</svg>'))
