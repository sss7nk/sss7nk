"""Small lunar vignettes and the two layouts of the developer's toolkit."""
import valley
from art import write, txt, petals, MILK, ROSE, GOLD, SOFT

MID = 'text-anchor="middle"'
END = 'text-anchor="end"'
MOTION = valley.MOTION + """<style>
@media (prefers-reduced-motion:no-preference) {
 .rise{animation:rise 1s ease-out both}
 .thread{animation:pass 12s ease-in-out infinite}
 .spark{animation:shine 5s ease-in-out var(--delay,0s) infinite}
 .halo{animation:bead 11.2s ease-in-out var(--delay,0s) infinite}
 .flight{animation:plane 6s ease-in-out infinite}
 .cycleIcon{animation:lift 11.2s ease-in-out var(--delay,0s) infinite}
 .pane{animation:pane 6.2s ease-in-out infinite}
 .caret{animation:write 5.6s steps(6) infinite}
 .trace{animation:trace 5.6s steps(6) infinite}
 .tilt{animation:tilt 6s ease-in-out infinite}
 .cycle{animation:cycle 11.2s ease-in-out var(--delay,0s) infinite}
 .tap{animation:tap 6s ease-in-out infinite}
}
@keyframes lift{0%,21%,100%{transform:translateY(0)}9%{transform:translateY(-5px)}}
@keyframes plane{0%,100%{transform:translate(0,0)}42%{transform:translate(12px,-7px) rotate(-8deg)}70%{transform:translate(8px,2px) rotate(4deg)}}
@keyframes bead{0%,24%,100%{opacity:0}10%{opacity:1;transform:rotate(150deg)}23%{transform:rotate(280deg)}}
@keyframes pane{0%,100%{transform:scaleX(.26)}50%{transform:scaleX(1)}}
@keyframes write{0%,20%{transform:translateX(-84px)}53%,92%{transform:translateX(0)}}
@keyframes trace{0%,20%{stroke-dashoffset:84}53%,92%{stroke-dashoffset:0}}
@keyframes tilt{0%,62%,100%{transform:rotate(0)}71%{transform:rotate(-12deg)}82%{transform:rotate(8deg)}}
@keyframes tap{0%,65%,85%,100%{opacity:.15}71%,79%{opacity:1}}
@keyframes cycle{0%,27%,100%{opacity:.08}13%{opacity:.88}}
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
    body += '<g class="rise">'+txt(113,65,label,58,MILK,'class="title"')+'</g>'
    body += txt(864,60,jp,25,GOLD,END+' letter-spacing="5"')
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
    if name == 'C++':
        return f'<path d="M0-26L23-13V13L0 26-23 13V-13Z" stroke="{color}" fill="none" stroke-width="2.8"/>'+txt(0,7,'C++',20,color,MID+' font-weight="bold"')
    if name == 'Python':
        return ''.join(f'<g transform="rotate({turn})"><path fill="{hue}" d="M-12-13V-18Q-12-25 0-25Q12-25 12-18V-8Q12-1 6-1H-5Q-15-1-15 9H-19Q-25 9-25-1Q-25-11-18-11H0V-13Z"/><circle cx="-6" cy="-19" r="2" fill="#211924"/></g>' for turn,hue in [(0,color),(180,MILK)])
    if name in ('TypeScript','JavaScript'):
        return f'<rect x="-22" y="-22" width="44" height="44" rx="6" fill="{color}"/>'+txt(17,15,'TS' if name=='TypeScript' else 'JS',25,'#211924',END+' font-weight="700"')
    if name == 'GitHub':
        return f'''<path fill="{color}" d="M0-25A25 25 0 0 0-8 24V18Q-16 20-19 11Q-16 9-14 14Q-11 16-8 14L-6 10Q-21 7-14-8L-14-17L-5-13Q0-15 6-13L14-17L14-8Q21 7 6 10Q9 12 8 24A25 25 0 0 0 0-25"/>'''
    result = f'<path d="{symbols[name]}" stroke="{color}" fill="none" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
    if name == 'Git':
        result += ''.join(f'<circle cx="{x}" cy="{y}" r="4.3" fill="{color}"/>' for x,y in [(-2,-5),(11,9),(-2,13)])
    return result


LANGUAGES = ['C#','C++','Python','TypeScript','JavaScript','PowerShell','HTML5','CSS3']
GROUPS = [
    ('Desktop', '.NET · WPF · SQLite', 'Electron', 'M-21-17H21V11H-21ZM-8 12V19M8 12V19M-15 19H15M-21-7H21'),
    ('Web', 'React · Node.js', 'Vite · pnpm', ''),
    ('Development', 'Git · GitHub Actions', 'GitHub · Playwright', 'M-12-11V12M-12 5Q-12 0 0 0T12-11M-12-21a5 5 0 1 0 .1 0M-12 12a5 5 0 1 0 .1 0M12-21a5 5 0 1 0 .1 0'),
    ('AI tools', 'ChatGPT · Codex', 'Prototyping & review', 'M0-21Q0-3 17 0Q0 3 0 21Q-3 3-17 0Q-3-3 0-21ZM15-19v10M10-14h10'),
]


def chapter(process, small):
    w = 640 if small else 1080
    h = (400 if process else 396) if small else (284 if process else 280)
    title = 'How I work' if process else 'Hi, I’m sss7nk.'
    jp = '制作の流れ' if process else 'ようこそ'
    body = MOTION
    if process:
        body += valley.study(small)
        lines = (['I sketch interfaces, build prototypes and', 'test how they feel to use. I use ChatGPT',
                  'and Codex to explore alternatives, review','code and work through bugs.'] if small else
                 ['I sketch interfaces, build prototypes and test how they', 'feel to use. I use ChatGPT and Codex to explore',
                  'alternatives, review code and work through bugs.'])
        if small:
            body += txt(38,128,jp,24,ROSE,'letter-spacing="4"')
        for j,line in enumerate(lines):
            body += txt(35,(202+47*j) if small else (139+45*j),line,28 if small else 27,MILK)
    else:
        body += valley.bay(small)
        if not small:
            body += star(743,49,.78,1)+star(851,23,.57,3)+star(994,66,.68,2)
        lines = (['I like figuring out what makes a', 'multiplayer game fun with',
                  'friends, or how a desktop tool', 'can save a few clicks every day.'] if small else
                 ['I like figuring out what makes a multiplayer game',
                  'fun with friends, or how a desktop tool can save',
                  'a few clicks every day.'])
        body += txt(38,187 if small else 132,'I’m an independent developer.',29 if small else 28,GOLD,'font-weight="bold"')
        for j,line in enumerate(lines):
            body += txt(38,(235+42*j) if small else (174+37*j),line,28 if small else 26,MILK)
        if small:
            body += txt(38,128,jp,24,ROSE,'letter-spacing="4"')
    body += '<g class="rise">'+txt(35,80,title,67 if small else 72,MILK,'class="title"')+'</g>'
    if not small:
        body += txt(469 if not process else 403,69,jp,24,ROSE,'letter-spacing="5"')
    file = 'process' if process else 'welcome'
    write(file+('-narrow' if small else '')+'.svg',w,h,title,body)


def kit(small):
    w,cols = (640,4) if small else (1120,8)
    block = 146 if small else 142
    y = 155 + block*((len(LANGUAGES)+cols-1)//cols)
    groups = 2 if small else 4
    row = 168 if small else 155
    tail = y+88+row*((len(GROUPS)+groups-1)//groups)
    h = tail+(114 if small else 79)
    body = MOTION + txt(35,64,'Languages',55,MILK,'class="title"')
    body += txt(w-34,57,'開発言語',23,GOLD,END+' letter-spacing="4"')
    body += txt(35,112,'Languages I use or have studied',25,SOFT)
    for i,name in enumerate(LANGUAGES):
        x = round((i%cols+.5)*(w-24)/cols)+12
        cy = 182+i//cols*block
        color = [ROSE,'#c6b6e4',GOLD,MILK][i%4]
        body += f'<g transform="translate({x} {cy})"><circle r="37" fill="#1e1925" stroke="#735363"/>'
        body += f'<g style="--delay:-{(8-i)*1.4:.1f}s"><path class="halo" d="M-39-17a42.5 42.5 0 0 1 77 0" fill="none" stroke="{color}" stroke-width="3" opacity="0"/><g class="cycleIcon">'
        body += f'<circle class="cycle" style="--delay:-{(8-i)*1.4:.1f}s" r="45" opacity=".15" fill="url(#halo)"/>'
        body += icon(name,color)+'</g></g>'+txt(0,79,name,25 if small else 23,MILK,MID)+'</g>'
    body += rule(w,y-7)
    body += txt(35,y+57,'Tools & frameworks',49 if small else 53,MILK,'class="title"')
    body += txt(w-34,y+52,'開発環境',23,GOLD,END+' letter-spacing="4"')
    for i,(name,first,second,path) in enumerate(GROUPS):
        x = round((i%groups)*(w-40)/groups)+35
        top = y+116+(i//groups)*row
        color = [GOLD,'#cab6e4',MILK,ROSE][i%4]
        body += f'<g transform="translate({x} {top})">'
        body += f'<g transform="translate(20 -9) scale(.8)" fill="none" stroke="{color}" stroke-width="3.3" stroke-linejoin="round">'
        if name=='Web':
            body += '<g class="turn"><circle r="4" fill="#cab6e4"/>'+''.join(f'<ellipse rx="25" ry="10" transform="rotate({a})"/>' for a in (0,60,120))+'</g>'
        else:
            body += f'<path d="{path}"/>'
        body += '</g>'+txt(51,0,name,30 if small else 29,color,'class="title"')
        body += txt(0,43,first,26 if small else 24,MILK)+txt(0,81,second,26 if small else 24,SOFT)+'</g>'
    body += f'<rect y="{tail-9}" width="{w}" height="124" fill="#18141e" opacity=".63"/>'
    body += f'<defs><pattern id="sea" width="56" height="28" patternUnits="userSpaceOnUse"><path d="M0 28a28 28 0 0 1 56 0M6 28a22 22 0 0 1 44 0M12 28a16 16 0 0 1 32 0M18 28a10 10 0 0 1 20 0" stroke="#cf9bad" fill="none" stroke-width="1.7"/></pattern></defs><rect x="{w-(126 if small else 304)}" y="{tail-9}" width="310" height="132" opacity=".29" fill="url(#sea)"/>'
    body += f'<g transform="translate(32 {tail+31})"><path class="flight" d="M0 0L45-16 37 18 21 6 13 14 13 3 35-10 10 5Z" fill="{ROSE}"/></g>'
    body += txt(101,tail+39,'Next experiment',26,ROSE,'font-weight="bold"')
    body += txt(101 if small else 356,tail+(79 if small else 39),'Telegram bots with Python',27,MILK)
    write('kit-narrow.svg' if small else 'kit.svg',w,h,'Languages, tools and frameworks',body)


if __name__ == '__main__':
    heading('projects','Selected public projects','公開作品',2)
    for small in (False,True):
        chapter(False,small)
        chapter(True,small)
        kit(small)
