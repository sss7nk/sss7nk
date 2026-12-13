"""Draw the four disciplines as a single moonlit landscape."""
from art import write, txt, MILK, ROSE, SOFT, GOLD
from chapters import MOTION, star, rule

AREAS = [
    ('Multiplayer games', 'Game design and Unity prototypes',
     'M-16-12H16Q23-12 26 9Q27 23 14 12L9 7H-9L-14 12Q-27 23-26 9Q-23-12-16-12ZM-16-1H-6M-11-6V4M11 1h.1M16-4h.1'),
    ('Desktop software', 'Windows apps and customization',
     'M-21-16H21V12H-21ZM-21-7H21M-8 12V19M8 12V19M-15 19H15M-11-7V12'),
    ('Web & UI/UX', 'Interactive tools and interfaces',
     'M-11-11L-22 0-11 11M11-11L22 0 11 11M5-18L-5 18'),
    ('Automation', 'Scripts and AI-assisted workflows',
     'M-16-10Q-9-24 8-17L17-9M17-19V-9H7M16 10Q9 24-8 17L-17 9M-17 19V9H-7M0-6L5 0 0 6-5 0Z')
]


def focus(narrow=False):
    width,height = (620,492) if narrow else (1100,310)
    body = MOTION + f'<circle class="glow" cx="{width-80}" cy="32" r="143" fill="url(#halo)"/>'
    body += txt(35,51,'What I build',39,MILK,'class="title"')
    body += txt(width-34,47,'開発分野',22,GOLD,'letter-spacing="4" text-anchor="end"')
    body += rule(width,72)
    for i,(name,desc,path) in enumerate(AREAS):
        x,y = (68,126+93*i) if narrow else (72+533*(i%2),133+98*(i//2))
        body += f'<g transform="translate({x} {y})">'
        tint = [ROSE,GOLD,'#cfbce6',ROSE][i]
        body += '<circle r="35" fill="#221d28" stroke="#755664"/>'
        motion = ('tilt','','','turn')[i]
        body += f'<g class="{motion}"><path stroke="{tint}" stroke-linecap="round" stroke-linejoin="round" d="{path}" fill="none" stroke-width="3.5"/>'
        if i==0:
            body += '<circle class="tap" cx="16" cy="-4" r="5" fill="#ffdbbb"/>'
        body += '</g>'
        if i==1:
            body += '<path d="M-4-3h19v10H-4Z" fill="#ead0a7" opacity=".27"/>'
        if i==2:
            body += star(25,-22,.65,2)
        body += txt(58,-3,name,33 if narrow else 31,MILK,'class="title"')
        body += txt(58,31,desc,26 if narrow else 23,SOFT)
        body += '</g>'
    body += f'<g transform="translate(0 {height-42}) scale({width/1100} 1)">'
    body += '<path fill="#66556d" d="M0 10L145 31 230 20 333 35 509 9 658 31 743 24 830 36 970 15 1100 30V42H0Z"/><path fill="#15131c" d="M0 3L205 34 287 29 421 39 606 25 787 38 910 20 955 29 1100 0V42H0Z"/>'
    body += '<g class="glow" fill="#ffdaa3"><path d="M120 32h6v3h-6zM131 32h4v3h-4zM137 32h6v3h-6zM902 24h7v3h-7zM914 24h5v3h-5z"/></g></g>'
    write('focus-narrow.svg' if narrow else 'focus.svg',width,height,'What I build',body)


if __name__ == '__main__':
    focus()
    focus(True)
