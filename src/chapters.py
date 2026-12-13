"""Small lunar vignettes and the two layouts of the developer's toolkit."""
from art import write, txt, petals, MILK, ROSE, GOLD, SOFT

MID = 'text-anchor="middle"'
END = 'text-anchor="end"'
MOTION = """<style>
@media (prefers-reduced-motion:no-preference) {
 .rise{animation:rise 1s ease-out both}
 .thread{animation:pass 12s ease-in-out infinite}
 .spark{animation:shine 5s ease-in-out var(--delay,0s) infinite}
 .caret{animation:shine 2.8s ease-in-out infinite}
}
@keyframes rise{from{opacity:.55;transform:translateY(6px)}}
@keyframes pass{0%,20%{stroke-dashoffset:150}80%,100%{stroke-dashoffset:-1150}}
@keyframes shine{0%,100%{opacity:.22}50%{opacity:1}}
</style>"""


def star(x, y, size, delay=0):
    return f'<g class="spark" fill="{GOLD}" style="--delay:-{delay}s" transform="translate({x} {y}) scale({size})"><path d="M0-12Q1-1 9 0Q1 1 0 12Q-1 1-9 0Q-1-1 0-12Z"/></g>'


def rule(width, y):
    return f'''<path d="M36 {y}H{width-36}" stroke="#c7a6b8" opacity=".32"/>
<path class="thread" d="M36 {y}H{width-36}" stroke="{GOLD}" stroke-width="2" stroke-dasharray="90 1600" opacity=".75"/>'''


def heading(file, label, jp, phase):
    # The moon follows the reader through three successive phases.
    shape = ('M0-24A24 24 0 1 0 23 7A22 22 0 0 1 0-24Z',
             'M0-24A24 24 0 0 0 0 24Z',
             'M0-24A24 24 0 1 0 .1-24Z')[phase]
    body = MOTION + f'''<g transform="translate(57 50)">
<circle class="glow" r="77" fill="url(#halo)"/><circle r="24" stroke="{GOLD}" opacity=".6" fill="none"/>
<path fill="#ffe5c7" d="{shape}"/></g>'''
    body += star(92,26,.76,phase)+star(27,71,.51,2)
    body += '<g class="rise">'+txt(120,67,label,54 if not phase else 48,MILK,'class="title"')+'</g>'
    body += txt(864,62,jp,29,GOLD,END+' letter-spacing="5"')
    body += rule(900,90)
    body += '<path d="M605 100L702 72 732 81 798 68 900 88V100Z" fill="#130f19" opacity=".38"/>'
    body += petals(900,100,2,.52)
    write(file+'.svg',900,100,label,body)


def icon(name, color):
    symbols = {
        'C#':'M-1-16H-10Q-24 0-10 16H-1M7-11L4 11M18-11L15 11M1-4H23M0 4H22',
        'PowerShell':'M-16-21H28L17 21H-28ZM-9-10L4 0-12 10M4 10H13',
        'Git':'M0-26L26 0 0 26-26 0ZM-12-14L11 9M-2-4V13M-2-5h.1M11 9h.1M-2 13h.1',
        'Vite':'M-24-15L0 25 24-15 13-13M-24-15L-12-13M-5-21L11-25 5-9 12-10-4 14 0 0-8 1Z',
        'pnpm':'M-20-20h9v9h-9ZM-5-20h9v9h-9ZM10-20h9v9h-9ZM-5-5h9v9h-9ZM10-5h9v9h-9ZM-20 10h9v9h-9ZM10 10h9v9h-9Z',
        'Actions':'M-11-23a11 11 0 1 0 .1 0M-14-16l7 4-7 4ZM-11-1V10Q-11 14-7 14H2M13 3a11 11 0 1 0 .1 0M8 14l4 4 6-8',
        'Playwright':'M-5-14Q10-6 24-17L23 3Q21 17 10 21Q-4 17-5 4ZM-10 12Q-23 7-23-8V-22Q-12-17 1-22V-17M1-2l4 1M14-1l4-1M4 7Q9 13 15 7M-18-10l4 1M-17 1l4-1',
        'HTML5':'M-20-22H20L16 18 0 23-16 18ZM10-12H-10L-9-2H9L8 10 0 13-8 10-9 6',
        'CSS3':'M-20-22H20L16 18 0 23-16 18ZM-10-12H10L8 10 0 13-8 10-9 6M-6-2H9',
    }
    if name in ('TypeScript','JavaScript'):
        return f'<rect x="-22" y="-22" width="44" height="44" rx="6" fill="{color}"/>'+txt(17,15,'TS' if name=='TypeScript' else 'JS',25,'#211924',END+' font-weight="700"')
    if name == 'GitHub':
        return f'''<path fill="{color}" d="M0-25A25 25 0 0 0-8 24V18Q-16 20-19 11Q-16 9-14 14Q-11 16-8 14L-6 10Q-21 7-14-8L-14-17L-5-13Q0-15 6-13L14-17L14-8Q21 7 6 10Q9 12 8 24A25 25 0 0 0 0-25"/>'''
    result = f'<path d="{symbols[name]}" stroke="{color}" fill="none" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
    if name == 'Git':
        result += ''.join(f'<circle cx="{x}" cy="{y}" r="4.3" fill="{color}"/>' for x,y in [(-2,-5),(11,9),(-2,13)])
    return result


def kit(narrow):
    w, cols = (640,3) if narrow else (1100,6)
    rows = 6//cols
    step = 135 if narrow else 127
    block = rows*step+96
    body = MOTION
    for i,(label,jp,items) in enumerate((
        ('Languages','開発言語',['C#','TypeScript','JavaScript','PowerShell','HTML5','CSS3']),
        ('Tools','開発ツール',['Git','GitHub','Vite','pnpm','Playwright','Actions']))):
        y = block*i
        body += txt(35,y+52,label,40,MILK,'class="title"')+txt(w-35,y+48,jp,23,GOLD,END+' letter-spacing="4"')
        body += rule(w,y+72)
        for j,name in enumerate(items):
            x = round((j%cols+.5)*(w-32)/cols)+16
            cy = y+126+j//cols*step
            tint = (ROSE,GOLD,'#cfbce6',MILK)[(j+i)%4]
            body += f'<g transform="translate({x} {cy})"><circle r="39" stroke="#755664" fill="#201a25"/>'
            body += f'<circle class="spark" style="--delay:-{j+i*.5}s" r="37" fill="url(#halo)" opacity=".4"/>'
            body += icon(name,tint)
            body += txt(0,77,'GitHub Actions' if name=='Actions' else name,25 if narrow else (22 if name=='Actions' else 24),SOFT,MID)+'</g>'
    write('kit-narrow.svg' if narrow else 'kit.svg',w,2*block+8,'Languages and tools',body)


if __name__ == '__main__':
    heading('welcome','Hi, I’m sss7nk.','ようこそ',0)
    heading('process','How I work','制作の流れ',1)
    heading('projects','Selected public projects','公開作品',2)
    kit(False)
    kit(True)
