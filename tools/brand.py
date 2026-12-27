"""Render the bilingual GitHub art with Onest, FontTools and CairoSVG."""
from pathlib import Path
import subprocess
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
import cairosvg

OUT=Path(__file__).resolve().parents[1]/'assets/brand'
def load(name):
    font=TTFont(subprocess.check_output(['fc-match','-f','%{file}',f'Onest:style={name}']).decode())
    assert 'Onest' in font['name'].getDebugName(1)
    return font
faces=[load('Regular'),load('Bold')]

def label(x,y,s,size,col,bold=0,space=0):
    face=faces[bold]
    gs=face.getGlyphSet()
    cmap=face.getBestCmap()
    scale=size/face['head'].unitsPerEm
    pos=0
    shapes=[]
    for char in s:
        glyph=gs[cmap[ord(char)]]
        pen=SVGPathPen(gs)
        glyph.draw(pen)
        if char!=' ':
            shapes.append(f'<path transform="translate({pos:.2f} 0)" d="{pen.getCommands()}"/>')
        pos+=glyph.width+space/scale
    return f'<g transform="translate({x} {y}) scale({scale:.6f} {-scale:.6f})" fill="{col}">'+''.join(shapes)+'</g>'

def circle(x,y,r,f):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
def mark(x,y,d,f,a):
    arc=[(-4,0),(-3,-1),(-2,-2),(-1,-2.5),(0,-2.65),(1,-2.5),(2,-2),(3,-1),(4,0)]
    points=arc+[(u,-v) for u,v in arc[1:-1]]
    return ''.join(circle(x+d*u,y+d*v,d*.432,f) for u,v in points)+circle(x,y,1.35*d,a)
def write(name,w,h,body,alt):
    doc=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{alt}</title>{body}</svg>'
    (OUT/(name+'.svg')).write_text(doc)
    return doc.encode()
for dark in [False,True]:
    bg,fg,accent=('#191918','#faf3e6','#ff654c') if dark else ('#f5f0e7','#191918','#eb3d27')
    mode='dark' if dark else 'light'
    for lang in ['ru','en']:
        ru=lang=='ru'
        name='Слопоскоп' if ru else 'Sloposkop'
        topic='ВИЗУАЛЬНЫЙ СЛОПОТРОН' if ru else 'VISUAL DESIGN REVIEW'
        slogan='Находит и убирает визуальный нейрослоп' if ru else 'Find and fix visual AI slop'
        base=f'<rect width="1280" height="440" fill="{bg}"/>'
        base+=label(46,57,topic,21,fg,0,.7)+label(37,225,name,123,fg,1,-5)+label(46,303,slogan,34,fg,0,-.8)
        base+=mark(1028,213,43,fg,accent)
        base+=''.join(circle(16+24*j,415,4,accent) for j in range(53))
        write('cover-'+lang+'-'+mode,1280,440,base,name+' · '+slogan)
        names=['разных работ','карточек','проверок','пар примеров'] if ru else ['distinct works','evidence cards','checks','example pairs']
        s=f'<rect width="1280" height="185" fill="{bg}"/>'
        for i,k in enumerate(names):
            x=35+320*i
            s+=label(x,97,['1 566' if ru else '1,566','576','40','50'][i],74,fg,1,-3)+label(x+2,144,k,25,fg)
            if i:s+=''.join(circle(x-33,37+j*18,3,accent) for j in range(7))
        write('numbers-'+lang+'-'+mode,1280,185,s,name+' · 1566 / 576 / 40 / 50')
logo=write('icon',256,256,'<rect width="256" height="256" rx="45" fill="#f5f0e7"/>'+mark(128,128,26,'#191918','#eb3d27'),'Sloposkop')
cairosvg.svg2png(bytestring=logo,write_to=str(OUT.parents[1]/'.claude-plugin/icon.png'))
