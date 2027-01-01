import json,math
S=json.load(open('numeri_6-8.json'))
star="M20 4 L24.4 14.6 L36 15.4 L27 22.8 L30 34 L20 27.8 L10 34 L13 22.8 L4 15.4 L15.600 14.600 Z"
flake='<path d="'+' '.join(f"M20 20 L{20+16*math.cos(a):.1f} {20+16*math.sin(a):.1f} M{20+10*math.cos(a):.1f} {20+10*math.sin(a):.1f} L{20+15*math.cos(a+.4):.1f} {20+15*math.sin(a+.4):.1f} M{20+10*math.cos(a):.1f} {20+10*math.sin(a):.1f} L{20+15*math.cos(a-.4):.1f} {20+15*math.sin(a-.4):.1f}" for a in [math.pi/6+i*math.pi/3 for i in range(6)])+'" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"></path>'
def icon(k,a,b,c):
    return {
    'stella':f'<path d="{star}" fill="{a}"></path>',
    'albero':f'<rect x="17.500" y="31" width="5" height="6" fill="{c}"></rect><path d="M20 3 L29 14 H25 L32 23 H27 L35 32 H5 L13 23 H8 L15 14 H11 Z" fill="{b}"></path><g fill="{a}"><circle cx="20" cy="4.500" r="3"></circle><circle cx="17" cy="20" r="2"></circle><circle cx="24" cy="27" r="2"></circle><circle cx="13" cy="28.500" r="2"></circle></g>',
    'fiocco':flake%b,
    'corno':f'<path d="M12 9 C11 22 17 33 33 36 C25 30 24 21 26 9 Z" fill="{b}"></path><path d="M10.500 9 L10 3 L15 6 L19 1.500 L23 6 L28 3 L27.500 9 Z" fill="{a}"></path>',
    'agrifoglio':f'<path d="M19 22 C15 20 13 23 10 20 C10 16 6 16 5 11 C9 12 11 8 14 10 C16 12 19 11 19 15 C21 17 20 20 19 22 Z" fill="{b}"></path><path d="M21 22 C25 20 27 23 30 20 C30 16 34 16 35 11 C31 12 29 8 26 10 C24 12 21 11 21 15 C19 17 20 20 21 22 Z" fill="{b}"></path><g fill="{a}"><circle cx="15.500" cy="27" r="4.500"></circle><circle cx="24.500" cy="27" r="4.500"></circle><circle cx="20" cy="34" r="4.500"></circle></g>',
    'candela':f'<path d="M20 2 C25 8 25.500 13 20 14.500 C14.500 13 15 8 20 2 Z" fill="{a}"></path><rect x="14" y="16" width="12" height="16" rx="2" fill="{b}"></rect><path d="M6 31 H34 C33 36 28 38 20 38 C12 38 7 36 6 31 Z" fill="{c}"></path>',
    'regalo':f'<rect x="6" y="18" width="28" height="19" rx="2" fill="{b}"></rect><rect x="4" y="12" width="32" height="8" rx="2" fill="{b}"></rect><rect x="17" y="12" width="6" height="25" fill="{c}"></rect><path d="M20 12 C10 12 8 3 14 3 C18 3 20 8 20 12 C20 8 22 3 26 3 C32 3 30 12 20 12 Z" fill="{a}"></path>',
    'campana':f'<circle cx="20" cy="33.500" r="3.500" fill="{c}"></circle><path d="M20 5 C12 5 10.500 12 10 19 C9.700 24 8 27 5 30 H35 C32 27 30.300 24 30 19 C29.500 12 28 5 20 5 Z" fill="{a}"></path><rect x="17.500" y="2" width="5" height="5" rx="2" fill="{c}"></rect>'}[k]
T=[('Agrifoglio','agrifoglio','#0B6E7D','#D5EFF2','#8CCAD3',('#FF8A7A','#BDF0C8','#FF8A7A')),
('Candele','candela','#8A4B08','#F7E9D2','#DDB98A',('#FFC21F','#FFFFFF','#FFC21F')),
('Regali','regalo','#B01E6A','#FBDDEB','#EA9CC3',('#FFC21F','#FFFFFF','#FFC21F'))]
cv=json.load(open('../design/canvas.json'))
x=1203+5*874
for s,(name,ic,col,tint,mid,cols) in enumerate(T):
    svg=lambda px,cs:f'<svg aria-hidden="true" width="{px}" height="{px}" viewBox="0 0 40 40">{icon(ic,*cs)}</svg>'
    body=''
    for k,g in enumerate(S[s]):
        cells=''
        for r in g:
            for n in r:
                cells+=(f'<div style="background: #FFFFFF; border-radius: 6px; display: flex; align-items: center; justify-content: center; font-size: 31px; line-height: 31px">{n}</div>\n' if n else f'<div style="background: {tint}; border-radius: 6px; display: flex; align-items: center; justify-content: center">{svg(24,(mid,mid,mid))}</div>\n')
        body+=f'''<div style="height: 160px; flex: none; box-sizing: border-box; background: {col}; border-radius: 10px; padding: 6px; display: flex; gap: 6px">
<div style="width: 54px; flex: none; display: flex; flex-direction: column; align-items: center; justify-content: space-between; padding: 4px 0; box-sizing: border-box; color: #FFFFFF">
{svg(36,cols)}
<div style="writing-mode: vertical-rl; transform: rotate(180deg); font-family: 'Berkshire Swash', serif; font-size: 20px; line-height: 24px">Tombola</div>
<div style="font-family: 'Barlow Semi Condensed', sans-serif; font-weight: 700; font-size: 14px; line-height: 16px">N. {s*6+k+31}</div>
</div>
<div style="flex: 1; min-width: 0; display: grid; grid-template-columns: repeat(9, minmax(0, 1fr)); grid-template-rows: repeat(3, minmax(0, 1fr)); gap: 4px; font-family: 'Alfa Slab One', serif; color: {col}">
{cells}</div>
</div>
'''
        if k<5: body+='<div style="height: 17px; flex: none; display: flex; align-items: center"><div style="flex: 1; border-top: 1px dashed #767676"></div></div>\n'
    f=f'Cartelle{s+6}.dc.html'
    open('../design/'+f,'w').write(f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>Cartelle, foglio {s+6}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&amp;family=Barlow+Semi+Condensed:wght@600;700&amp;family=Berkshire+Swash&amp;display=swap">
<style>
body{{margin:0}}
a{{color:{col}}}a:hover{{color:#1B1B2A}}
</style>
</helmet>
<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 0 40px; background: #FFFFFF; display: flex; flex-direction: column; justify-content: center; overflow: hidden">
{body}</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":794,"height":1123}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
    cv['boards'][f]=dict(x=x,y=0,w=794,h=1123,title=f'Cartelle {s+6} · {name}',paper='a4'); f in cv['order'] or cv['order'].append(f); x+=874
json.dump(cv,open('../design/canvas.json','w'),ensure_ascii=False)
