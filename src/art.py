"""Render the profile artwork with Python 3.10+ and the standard library."""
from pathlib import Path
from base64 import b64encode
from random import Random
from html import escape
from lettering import LINES

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets'
OUT.mkdir(exist_ok=True)
MILK, ROSE, SOFT, GOLD = '#fff5ef', '#f29aac', '#d2c8d7', '#ead0a7'
STYLE = """
text{font-family:Arial,'Yu Gothic',sans-serif}
.title{font-family:Georgia,'Times New Roman',serif}
@media (prefers-reduced-motion:no-preference){
 .wind{animation:drift var(--t) linear var(--d) infinite}
 .turn{animation:turn 18s linear infinite}
 .float{animation:fly 6s ease-in-out infinite}
 .glow{animation:glow 5s ease-in-out infinite alternate}
}
@keyframes drift{0%{transform:translate(0,-45px) rotate(0deg)}
 45%{transform:translate(-85px,var(--mid)) rotate(155deg)}
 75%{transform:translate(-80px,var(--low)) rotate(280deg)}
 100%{transform:translate(-180px,var(--end)) rotate(400deg)}}
@keyframes turn{to{transform:rotate(360deg)}}
@keyframes fly{50%{transform:translateY(-6px) rotate(3deg)}}
@keyframes glow{from{opacity:.42}to{opacity:.95}}
"""
def write(name,w,h,label,body):
    styles = STYLE
    if name != 'moon.svg':
        styles += """
text{font-family:'Segoe UI',Arial,'Yu Gothic',sans-serif}
.title{font-family:Georgia,'Yu Mincho',serif}
.jp{font-family:'Yu Mincho','Hiragino Mincho ProN','Noto Serif CJK JP',serif;font-weight:600}
@media (prefers-reduced-motion:no-preference){
 .haze{animation:move 11s ease-in-out infinite alternate}
 .lantern{animation:light 3.6s ease-in-out infinite alternate}
 .ripple{animation:rings 4.6s ease-out infinite}
}
@keyframes move{from{transform:translateX(-34px)}to{transform:translateX(42px)}}
@keyframes light{from{opacity:.13}to{opacity:.95}}
@keyframes rings{0%{opacity:0;transform:scale(.3)}24%{opacity:.82}100%{opacity:0;transform:scale(1.2)}}
"""
    data = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{escape(label)}</title>
<style>{styles}</style>
<defs><linearGradient id="ink" x2="1" y2=".35">
<stop stop-color="#18151e"/><stop offset=".65" stop-color="#29232f"/><stop offset="1" stop-color="#493744"/>
</linearGradient><radialGradient id="halo"><stop stop-color="#ffdabe" stop-opacity=".45"/><stop offset="1" stop-color="#ffdcba" stop-opacity="0"/></radialGradient>
<clipPath id="frame"><rect width="{w}" height="{h}" rx="{w//64}"/></clipPath></defs>
<g clip-path="url(#frame)"><rect width="100%" height="100%" fill="url(#ink)"/>
{body}</g></svg>
"""
    (OUT/name).write_text(data,encoding='utf-8',newline='\n')


def txt(x,y,s,size=24,color=MILK,extra=''):
    if s in LINES and 'class="title"' in extra:
        width, outline = LINES[s]
        scale = size/400
        return (f'<g transform="translate({x} {y}) scale({scale} -{scale})">'
                f'<title>{escape(s)}</title><path fill="{color}" d="{outline}"/></g>')
    if any(ord(c) >= 0x3000 for c in str(s)):
        extra += ' class="jp"'
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" {extra}>{escape(str(s))}</text>\n'


def petals(w,h,count,scale):
    rng = Random(7)
    body = ''
    for i in range(count):
        x = rng.randrange(25,w+110)
        y = rng.randrange(10,h-10)
        duration = rng.randrange(10,21)
        factor = round(scale*rng.uniform(.52,1.22),2)
        body += f"""<g transform="translate({x} 0)"><g class="wind" transform="translate(0 {y})" style="--t:{duration}s;--d:-{rng.randint(1,80)}s;--mid:{int(h*.43)}px;--low:{int(h*.76)}px;--end:{h+50}px">
<path transform="scale({factor})" d="M-12 5Q-4-10 10-7L8-4 12-4Q8 8-12 5" fill="{rng.choice([ROSE,'#ffcee0','#bf647f'])}" opacity=".84"/></g></g>"""
    return body


def banner():
    jpg = b64encode((ROOT/'src/cel.jpg').read_bytes()).decode('ascii')
    scene = f'<image width="2172" height="724" xlink:href="data:image/jpeg;base64,{jpg}"/>'
    scene += '<circle class="glow" cx="290" cy="142" r="205" fill="url(#halo)"/>'
    scene += petals(2172,724,18,1.25)
    scene += '<g transform="translate(59 632)"><rect width="55" height="55" rx="8" fill="#962e48" stroke="#ffc9b8" stroke-width="2"/><path d="M10 13H44L23 43M11 27H43" stroke="#fff1df" stroke-width="4" fill="none"/></g>'
    scene += txt(136,677,'SSS7NK',51,MILK,'class="title" letter-spacing="9"')
    write('moon.svg',2172,724,'SSS7NK · 月夜',scene)


def record():
    grooves = ''.join(f'<circle r="{r}" fill="none" stroke="#756274" opacity=".55"/>' for r in range(32,79,5))
    return f"""<g class="turn"><circle r="84" fill="#15121a" stroke="#ddb9a5" stroke-width="2"/>
{grooves}<path fill="#f3d9df" opacity=".18" d="M0 0L-70-41A81 81 0 0 1-49-64ZM0 0L70 41A81 81 0 0 1 49 64Z"/>
<circle r="29" fill="#a23452"/><circle r="22" stroke="#ffbea7" fill="none"/>
<path d="M-18 0Q-5-9 10-14Q7 0-18 0" fill="#ffdec5"/><circle r="5" fill="#1e1520"/></g>"""


def crane():
    return """<g class="float">
<path fill="#e1bdce" d="M-82-56L-32 31 16 42 39 12Z"/>
<path fill="#fff1df" d="M-82-56L-12 23 14 9Z"/>
<path fill="#b25770" d="M-32 31L-56-8-92-2-53-21 7 28Z"/>
<path fill="#e2a5b4" d="M-32 31L-53-21-9 17Z"/>
<path fill="#fff1df" d="M-22 21L59-71 28 16 16 42Z"/>
<path fill="#b9a2c2" d="M-22 21L59-71 2 15Z"/>
<path fill="#cc788e" d="M2 15L88-11 16 42Z"/>
<path fill="#90344e" d="M2 15L88-11 34 15Z"/></g>"""


def card(music,small):
    w,h = (640,292) if small else (1040,254)
    x = 34 if small else 36
    title,jp,stack,detail = (
        ('SenkifyMH','音楽','C#   /   .NET   /   WPF   /   SQLite',
         ['A local music player with a','compact Windows overlay.']) if music else
        ('Telegram Wrapped','記録','TypeScript   /   React   /   Electron',
         ['Turn a chat export into a','year of animated stories.']))
    cx = w-(103 if small else 155)
    art = f'<g transform="translate({cx} {h//2}) scale({.78 if small else 1})">'
    art += '<circle class="glow" r="176" fill="url(#halo)"/>'
    if music:
        art += """<style>
@media(prefers-reduced-motion:no-preference){.sound{animation:beat 1.6s ease-in-out infinite alternate}}
@keyframes beat{0%{transform:scaleY(.28)}45%{transform:scaleY(1)}78%{transform:scaleY(.38)}100%{transform:scaleY(.77)}}
</style>"""
        for i in range(-14 if small else -13,20):
            height = 12+(i*17)%33
            art += f'<path class="sound" style="animation-delay:-{(i*57)%38/15:.2f}s" d="M{i*10} -{height}v{2*height}" stroke="#eca2b5" opacity=".54" stroke-width="4" stroke-linecap="round"/>'
        art += '<circle r="101" stroke="#e1b4a1" stroke-width="1" opacity=".88" fill="#362738"/>'
        art += record()
        art += """<path d="M92-70L79-18 50 9" stroke="#ffe0bd" stroke-width="5" fill="none"/>
<path d="M61 0L45 16" stroke="#cf708a" stroke-width="10"/><circle cx="92" cy="-70" r="11" fill="#382536" stroke="#e7c4a8" stroke-width="4"/>"""
    else:
        art += """<circle cy="-11" r="91" fill="none" stroke="#d4abaf" opacity=".55"/>
<path class="haze" d="M-157-104L-136-106Q-108-120-77-108L-22-105ZM28-66Q74-74 90-73L179-66Z" fill="#ebcad3" opacity=".48"/>
<g transform="translate(-8 70)" fill="none" stroke="#ffdad5" stroke-width="2">
<ellipse rx="87" ry="12" opacity=".25"/><ellipse class="ripple" rx="114" ry="17"/>
<ellipse class="ripple" rx="114" ry="17" style="animation-delay:-2.3s"/></g>"""
        art += crane()
    art += '</g>'+petals(w,h,4,.55)
    art += txt(x,43,('01' if music else '02')+'   /   '+jp,23,ROSE,'letter-spacing="3"')
    art += txt(x,110,title,51 if small else 65,MILK,'class="title"')
    if small:
        art += txt(x,167,detail[0],29)+txt(x,207,detail[1],29)
    else:
        art += txt(x,169,' '.join(detail),28)
    art += txt(x,h-31,stack,25,GOLD)
    art += f'<path d="M{w-50} 47l24-24m-22 0h22v22" stroke="{MILK}" stroke-width="3" fill="none"/>'
    name = 'music' if music else 'stories'
    write(name+('-narrow' if small else '')+'.svg',w,h,title,art)


def footer():
    body = '''<circle class="glow" cx="746" cy="103" r="209" fill="url(#halo)"/>
<circle cx="746" cy="103" r="67" fill="#ffe7cc"/>
<path class="haze" fill="#efcbcd" opacity=".55" d="M570 95Q657 81 719 93L880 99 746 101ZM721 67Q773 61 800 59L855 65Z"/>
<path fill="#8a6e83" d="M259 182L476 124 532 131 631 100 703 126 774 115 878 145 1040 105V222H259Z"/>
<path fill="#544258" d="M0 139L87 147 168 139 320 163 406 143 533 166 680 133 754 154 848 110 939 129 1040 99V222H0Z"/>
<path fill="#312638" d="M0 130L137 178 215 160 296 184 422 155 510 181 660 170 715 182 835 154 998 129 1040 137V222H0Z"/>
<path fill="#16121d" d="M0 151L116 171 182 182 251 177 390 204 614 193 760 187 872 146 1040 128V222H0Z"/>
<g transform="translate(902 32)" fill="#211a29">
<path d="M0 0L3 25H-3ZM-15 44H15V129H-15Z"/>'''
    for level in range(4):
        body += f'<g transform="translate(0 {24+level*23}) scale({1+level*.18} 1)"><path d="M0 0Q15 17 33 12L27 18Q0 24-27 18L-33 12Q-15 17 0 0Z"/><path d="M-10 22h3v5h-3zM-2 22h3v5h-3zM6 22h3v5h-3z" fill="#d79e87"/></g>'
    body += '</g><path fill="#120f19" d="M1040 54L963 74 944 68 953 80 915 101 959 88 980 104 1010 100 1040 123Z"/>'
    rng = Random(21)
    for i in range(38):
        x,y = rng.randrange(340,1030),rng.randrange(8,145)
        if (x-746)**2+(y-103)**2 > 5500:
            body += f'<circle cx="{x}" cy="{y}" r="{rng.choice([1,1.8])}" fill="#f3cfbe" opacity=".65"/>'
    body += txt(48,68,'またね',32,ROSE,'letter-spacing="8"')
    body += txt(46,132,'See you again.',70,MILK,'class="title"')
    body += petals(1040,222,10,.78)
    write('dusk.svg',1040,222,'またね · See you again',body)


if __name__ == '__main__':
    banner()
    for compact in (True,False):
        for audio in (True,False):
            card(audio,compact)
    footer()
