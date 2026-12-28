"""Render the bilingual GitHub art with Onest, FontTools and CairoSVG."""
from pathlib import Path
import subprocess
from corpus import count

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
import cairosvg

counts = count()
OUT=Path(__file__).resolve().parents[1]/'assets/brand'
def load(name):
    font=TTFont(subprocess.check_output(['fc-match','-f','%{file}',f'Onest:style={name}']).decode())
    assert 'Onest' in font['name'].getDebugName(1)
    return font
faces=[load('Regular'),load("Black")]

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
def mark(x,y,scale):
    # A pair of presentation slides, with an eye on the foreground slide.
    return f"""<g transform="translate({x} {y}) scale({scale})">
        <rect width="161" height="114" rx="19" fill="#0745df"/>
        <rect x="31" y="31" width="166" height="114" rx="19" fill="#ff6245"/>
        <path d="M58 88 Q114 20 170 88 Q114 156 58 88Z" fill="#fff9ef"/>
        {circle(114,88,22,'#0a142e')}
        {circle(121,81,5,'#fff9ef')}
    </g>"""
def write(name,w,h,body,alt):
    doc=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{alt}</title>{body}</svg>'
    (OUT/(name+'.svg')).write_text(doc)
    return doc.encode()
for dark in [False,True]:
    bg,fg,blue,rule=('#0a142e','#fff6eb','#9ebdff','#3a4967') if dark else ('#fbf3e8','#09132c','#0745df','#d8ccbd')
    mode='dark' if dark else 'light'
    for lang in ['ru','en']:
        ru=lang=='ru'
        name='Слопоскоп' if ru else 'Sloposkop'
        size,tracking=132,-4
        font=faces[1]
        width=sum(font.getGlyphSet()[font.getBestCmap()[ord(c)]].width for c in name)*size/font['head'].unitsPerEm+tracking*(len(name)-1)
        left=round((1280-width-222)/2)
        base=f'<rect width="1280" height="500" fill="{bg}"/>'
        lockup=mark(left,178,1)+label(left+222,295,name,size,fg,1,tracking)
        base+=lockup
        write('cover-'+lang+'-'+mode,1280,500,base,name)
        # Shorter banner brings the first worked example into view in the README.
        compact=f'<rect width="1280" height="304" fill="{bg}"/><g transform="translate(0 -98)">{lockup}</g>'
        write('header-'+lang+'-'+mode,1280,304,compact,name)
        if not dark:
            social=f'<rect width="1280" height="640" fill="{bg}"/><g transform="translate(0 70)">{lockup}</g>'
            write('social-'+lang,1280,640,social,name)
        names=['источников','записей в атласе','проверок','пар примеров'] if ru else ['sources','atlas records','checks','example pairs']
        numbers=[format(counts[key], ',').replace(',', ' ' if ru else ',') for key in ('total','observations','rules','examples')]
        s=f'<rect width="1280" height="204" fill="{bg}"/>'
        for i,k in enumerate(names):
            x=43+320*i
            s+=label(x,109,numbers[i],74,blue,1,-3)+label(x+2,155,k,26,fg)
            if i:s+=f'<path d="M{i*320} 44v116" stroke="{rule}" stroke-width="2"/>'
        write('numbers-'+lang+'-'+mode,1280,204,s,name+' · '+' / '.join(numbers))
logo=write('icon',256,256,'<rect width="256" height="256" rx="45" fill="#fbf3e8"/>'+mark(16,46,1.135),'Sloposkop')
cairosvg.svg2png(bytestring=logo,write_to=str(OUT.parents[1]/'.claude-plugin/icon.png'))
(OUT.parents[1]/'docs/mark.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 197 145">'+mark(0,0,1)+'</svg>')
