"""Layered scenery for the text panels. All coordinates are local to a vignette."""
from random import Random

MOTION = """<style>
@media(prefers-reduced-motion:no-preference){
 .reflect{animation:water 3.4s ease-in-out infinite alternate}
 .rope{animation:sway 4.7s ease-in-out infinite alternate}
 .train{animation:cross 19s linear infinite}
 .steam{animation:steam 3.7s ease-out infinite}
 .firefly{animation:lights 7s ease-in-out infinite}
}
@keyframes water{0%{opacity:.23;transform:scaleX(.7)}100%{opacity:.93;transform:scaleX(1.16)}}
@keyframes sway{from{transform:rotate(-8deg)}to{transform:rotate(11deg)}}
@keyframes cross{from{transform:translateX(-212px)}to{transform:translateX(1120px)}}
@keyframes steam{0%{transform:translate(1px,4px);opacity:0}44%{opacity:.75}100%{transform:translate(8px,-21px);opacity:0}}
@keyframes lights{0%,100%{opacity:0}45%{opacity:1;transform:translate(11px,-19px)}85%{opacity:.25;transform:translate(17px,-24px)}}
</style>"""


def pines(count, start, step, seed):
    rng = Random(seed)
    return ''.join(f'<path transform="translate({start+i*step} {rng.randint(-3,4)}) scale({rng.randint(38,120)/100})" d="M0-29L-5-17H-3L-9-8H-5L-11 0H11L5-8H9L3-17H5Z"/>' for i in range(count))


def lights():
    rng = Random(31)
    return ''.join(f'<circle class="firefly" cx="{rng.randrange(707,1080)}" cy="{rng.randrange(38,268)}" r="{rng.choice([1,1.5,2])}" style="animation-delay:-{i*.73:.2f}s"/>' for i in range(13))


def bay(small):
    # The roof above gives way to a shrine at the water's edge.
    landscape = f"""
<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#292532"/><stop offset=".62" stop-color="#856278"/><stop offset="1" stop-color="#372e42"/></linearGradient>
<linearGradient id="shore"><stop stop-color="#19151f"/><stop offset=".56" stop-color="#28222f"/><stop offset=".79" stop-color="#28222f" stop-opacity="0"/></linearGradient>
</defs>
<rect width="1080" height="280" fill="url(#sky)"/>
<circle class="glow" cx="903" cy="135" r="217" fill="url(#halo)"/>
<g fill="#e1bbc9" opacity=".53" class="haze"><path d="M630 101L690 94Q724 77 775 88Q814 78 833 90L968 98Z M897 51Q950 49 976 41Q1008 27 1036 39L1124 44Z"/></g>
<path d="M543 165L665 104 708 126 795 58 832 87 861 97 902 119 932 108 989 123 1040 87 1102 63V199H543Z" fill="#6a536b"/>
<path d="M754 91L795 58 832 87 803 76 812 90 790 72 780 83 782 75Z" fill="#f3d9d4" opacity=".65"/>
<path d="M460 165L640 177 747 114 810 144 851 131 932 161 998 121 1035 129 1080 111V194H460Z" fill="#48384e"/>
<path d="M460 172L646 181 777 148 863 177 948 171 1080 132V204H460Z" fill="#30263b"/>
<g transform="translate(748 173) scale(.5)" fill="#30263b">{pines(18,0,10,3)}</g>
<path d="M460 191H1080V280H460Z" fill="#524058"/>
<path d="M560 192H1080M708 201H891M940 210H1080M795 241H1040" stroke="#ae8295" opacity=".67"/>
<g transform="translate(900 195)" stroke="#ffdbbf" stroke-linecap="round" stroke-width="2">
"""
    for j in range(7):
        a,b = 11+j*5, 23+j*7
        landscape += f'<path class="reflect" style="animation-delay:-{j*.91:.2f}s" d="M-{b} {j*9}h{a}m6 0h{a}m9 0h13"/>'
    landscape += """</g>
<g transform="translate(919 117)">
<path d="M-45 0L-49 90H-37L-34 0ZM34 0L37 90H49L45 0Z" fill="#662d44"/>
<path d="M-44 4L-48 84M35 3L38 85" stroke="#ea9a91" stroke-width="2"/>
<path fill="#221b2a" d="M-82-23Q0-8 82-23L75-11Q0 3-75-11ZM-53 77H-35V92H-53ZM35 77H53V92H35Z"/>
<path d="M-71-10Q0 2 71-10L66-1Q0 9-66-1ZM-64 17H64V25H-64Z" fill="#943f54"/>
<path d="M-82-24Q0-9 82-24M-63 17H63" stroke="#efac94" stroke-width="2" fill="none"/>
<path fill="#362433" stroke="#c99377" d="M-7 0H7V20H-7Z"/>
<path d="M-37 29Q0 47 37 29" stroke="#ebbf97" fill="none" stroke-width="2"/>
<g fill="#ffead0">"""
    for x,y in [(-24,34),(-9,38),(9,38),(24,34)]:
        landscape += f'<g transform="translate({x} {y})"><path class="rope" d="M-2 0H2V5L5 6V12H1V8H-2Z"/></g>'
    landscape += f"""</g></g>
<path d="M1014 228L1048 208 1080 206V280H0V249L506 268 676 240 751 222 823 238 762 246 706 263 893 273Z" fill="#1b1622"/>
<g transform="translate(1040 213)" fill="#1b1622">{pines(5,0,12,8)}</g>
<g fill="#ffe1ae">{lights()}</g>
<path d="M1080 0H940L944 6 986 20 977 23 991 28 1063 51 1080 67Z" fill="#16121e"/>
<path d="M962 5L1080 42M1025 0L1080 19" stroke="#735264" stroke-width="3"/>
"""
    if small:
        landscape = landscape.replace('offset=".56"', 'offset=".66"').replace('offset=".79"', 'offset=".84"')
        return ('<defs><linearGradient id="veil" x2="0" y2="1"><stop stop-color="white" stop-opacity="0"/><stop offset=".29" stop-color="white"/></linearGradient>'
                '<mask id="fade" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="280"><rect width="1080" height="280" fill="url(#veil)"/></mask></defs>'
                '<g transform="translate(-19 195) scale(.63 .72)"><g mask="url(#fade)">'+landscape+'</g></g>'
                '<rect width="640" height="396" fill="url(#shore)"/>')
    return landscape+'<rect width="1080" height="280" fill="url(#shore)"/>'


def rail(w,h):
    scene = f"""<g transform="translate(0 {h-72}) scale({w/1100:.4f} 1)">
<path fill="#55455d" d="M0 4L111 26 180 19 340 48 420 23 466 37 586 13 639 22 667 21 814 48 959 27 1100 8V72H0Z"/>
<path fill="#392f43" d="M0 40L68 22 222 50 370 39 500 60 693 34 773 51 862 32 1005 40 1100 13V72H0Z"/>
<g fill="#211c2b" transform="translate(10 52) scale(.74 .71)">{pines(14,0,15,12)}</g>
<g fill="#191522"><path d="M0 48H1100V54H0ZM0 61Q220 35 445 71Q577 60 772 70L1100 37V72H0Z"/>"""
    for x in range(170,990,77):
        scene+=f'<path d="M{x} 52l9 9 2 12h10l2-12 9-9Z"/>'
    for x in range(50,1190,138):
        scene+=f'<path d="M{x} 48V12m-5 5h15m-10 0q68 11 138 0" fill="none" stroke="#1b1723" stroke-width="2"/>'
    scene += '</g><g class="train" style="animation-delay:-8s">'
    for x in (0,61,122):
        scene+=f'<g transform="translate({x} 32)"><path fill="#292432" stroke="#ba91a0" d="M0 15V4Q0 0 4 0H51L59 8V15Z"/><path d="M1 12H57" stroke="#ca667f"/><path d="M5 6H49" stroke="#ffdfae" stroke-width="5" stroke-dasharray="6 3"/></g>'
    return scene+'<circle cx="181" cy="42" r="19" fill="url(#halo)"/><circle cx="181" cy="42" r="2" fill="#ffeacc"/></g></g>'


def study(small):
    pos = 'translate(448 0) scale(.55)' if small else 'translate(750 1)'
    return f"""<g transform="{pos}">
<defs><clipPath id="window"><circle cx="175" cy="142" r="118"/></clipPath>
<linearGradient id="view" x2="0" y2="1"><stop stop-color="#43384d"/><stop offset="1" stop-color="#966e7c"/></linearGradient></defs>
<circle class="glow" fill="url(#halo)" cx="177" cy="132" r="231"/>
<g clip-path="url(#window)">
<rect width="320" height="278" fill="url(#view)"/>
<circle cx="205" cy="82" r="80" fill="url(#halo)"/>
<path d="M211 50A34 34 0 1 0 237 95A37 37 0 0 1 211 50Z" fill="#ffe2c4"/>
<path class="haze" fill="#e5c4d2" opacity=".66" d="M28 115L119 108Q141 98 170 107L244 112ZM147 72Q176 66 194 69L286 73Z"/>
<path d="M40 143L128 113 184 144 233 126 310 165V274H40Z" fill="#52435c"/>
<g fill="#2d2639" transform="translate(190 170)">{pines(9,0,13,16)}</g>
<path d="M30 166H310V269H30Z" fill="#211c2b"/>
<path d="M93 0V198M108 0V198M255 0V198M270 0V198M20 124H308" stroke="#271e2d" stroke-width="5"/>
</g>
<circle cx="175" cy="142" r="118" fill="none" stroke="#1c1824" stroke-width="9"/>
<circle cx="175" cy="142" r="124" fill="none" stroke="#b48b90" stroke-width="1.6"/>
<path d="M5 239H324L371 291H-36Z" fill="#201a26"/>
<path d="M9 239H319" stroke="#99727a" stroke-width="2"/>
<g transform="translate(228 194)">
<path class="steam" d="M15-4C2-23 32-19 18-38M26-3Q37-14 30-22" fill="none" stroke="#ffe0d9" stroke-width="3"/>
<path d="M34 10Q64 5 54 24Q49 34 35 32" fill="none" stroke="#dfa9a7" stroke-width="5"/>
<path d="M0 1H43L38 40Q22 48 5 40Z" fill="#aa566a"/><ellipse cx="22" cy="1" rx="21" ry="4" fill="#422839" stroke="#fdd1bb" stroke-width="2"/>
<path d="M8 26Q19 15 27 23T42 18" fill="none" stroke="#ffdfbf" stroke-width="2"/></g>
<g transform="translate(21 111) scale(.86)">
<rect x="7" y="12" width="207" height="128" rx="10" fill="#181620" stroke="#ca9e9c" stroke-width="3"/>
<path d="M-11 147H232L225 155H-4Z" fill="#d1acb0"/><path d="M88 147H138" stroke="#463344" stroke-width="4"/>
<g fill="none" stroke-width="6" stroke-linecap="round">
<path stroke="#ec98ab" d="M30 38h33M44 62H85M30 114h14"/>
<path stroke="#c3acd9" d="M79 38h65M101 62h19"/>
<path stroke="#f4e3d7" d="M158 38h30M136 62h28"/>
<path class="trace" stroke="#efd0a0" stroke-dasharray="84 84" d="M60 88h84"/>
<path class="caret" stroke="#f8d7a9" stroke-width="3" d="M154 80v16"/></g></g></g>"""
