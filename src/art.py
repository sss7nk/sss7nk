"""Render the profile artwork with Python 3.10+ and the standard library."""
from pathlib import Path
from base64 import b64encode
from random import Random
from html import escape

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
    data = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{escape(label)}</title>
<style>{STYLE}</style>
<defs><linearGradient id="ink" x2="1" y2=".35">
<stop stop-color="#18151e"/><stop offset=".65" stop-color="#29232f"/><stop offset="1" stop-color="#493744"/>
</linearGradient><radialGradient id="halo"><stop stop-color="#ffdabe" stop-opacity=".45"/><stop offset="1" stop-color="#ffdcba" stop-opacity="0"/></radialGradient>
<clipPath id="frame"><rect width="{w}" height="{h}" rx="{w//64}"/></clipPath></defs>
<g clip-path="url(#frame)"><rect width="100%" height="100%" fill="url(#ink)"/>
{body}</g></svg>
"""
    (OUT/name).write_text(data,encoding='utf-8',newline='\n')


def txt(x,y,s,size=24,color=MILK,extra=''):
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
    w,h = (640,252) if small else (1040,218)
    x = 28 if small else 44
    title,jp,stack,detail = (
        ('SenkifyMH','音楽','C#   /   .NET   /   WPF   /   SQLite',
         ['A local music player with a','compact Windows overlay.']) if music else
        ('Telegram Wrapped','記録','TypeScript   /   React   /   Electron',
         ['Turn a chat export into a','year of animated stories.']))
    cx = w-(85 if small else 155)
    art = f'<g transform="translate({cx} {h//2}) scale({.73 if small else 1})">'
    art += '<circle r="101" stroke="#c6a4af" stroke-width="1" opacity=".45" fill="none"/>'
    art += record() if music else crane()
    art += '</g>'+petals(w,h,5,.57)
    art += txt(x,41,('01' if music else '02')+'   /   '+jp,22,ROSE,'letter-spacing="3"')
    art += txt(x,96,title,48 if small else 54,MILK,'class="title"')
    if small:
        art += txt(x,142,detail[0],28)+txt(x,177,detail[1],28)
    else:
        art += txt(x,143,' '.join(detail),28)
    art += txt(x,h-25,stack,24,GOLD)
    art += f'<path d="M{w-50} 47l24-24m-22 0h22v22" stroke="{MILK}" stroke-width="3" fill="none"/>'
    name = 'music' if music else 'stories'
    write(name+('-narrow' if small else '')+'.svg',w,h,title,art)


def footer():
    body = '<circle cx="521" cy="88" r="53" fill="#fae8d1"/><circle class="glow" cx="521" cy="88" r="126" fill="url(#halo)"/>'
    body += '<path fill="#69576c" d="M0 60L89 40 170 62 209 58 362 94 445 75 548 100 668 60 769 78 910 35 1040 74V142H0Z"/><path fill="#362c3f" d="M0 30L210 103 351 88 521 121 612 86 671 91 831 51 912 58 1040 8V142H0Z"/><path fill="#19151f" d="M0 77L160 104 280 101 487 132 803 98 935 85 1040 63V142H0Z"/>'
    body += txt(43,79,'またね',30,MILK,'letter-spacing="5"')+petals(1040,142,9,.65)
    write('dusk.svg',1040,142,'See you again',body)


if __name__ == '__main__':
    banner()
    for compact in (True,False):
        for audio in (True,False):
            card(audio,compact)
    footer()
