"""Only read the two named public GitHub repositories. Never store raw API data."""
from collections import Counter
import json
from urllib.request import Request, urlopen
from art import write, txt, GOLD, MILK, ROSE, SOFT

PROJECTS = ('SenkifyMH', 'Telegram-Wrapped')


def public(path):
    req = Request('https://api.github.com/repos/sss7nk/' + path,
                  headers={'User-Agent':'sss7nk-profile', 'Accept':'application/vnd.github+json'})
    with urlopen(req, timeout=20) as res:
        if res.url != req.full_url:
            raise ValueError('Check the project URL')
        return json.load(res)


def collect():
    languages = Counter()
    hours = [0]*8
    releases = 0
    for name in PROJECTS:
        repo = public(name)
        if repo['visibility'] != 'public' or repo['full_name'] != 'sss7nk/'+name:
            raise ValueError('Check project visibility')
        sizes = public(name+'/languages')
        if not sizes:
            raise ValueError('Missing GitHub statistics')
        languages.update(sizes)
        for item in public(name+'/commits?per_page=100'):
            if (item.get('author') or {}).get('login') == 'sss7nk':
                hour = int(item['commit']['author']['date'][11:13])
                hours[hour//3] += 1
        releases += sum(not r['draft'] for r in public(name+'/releases?per_page=100'))
    return languages,hours,releases


def render(languages,hours,releases):
    center = 'text-anchor="middle"'
    chart = txt(32,55,'Project activity',39,MILK,'class="title"')
    chart += txt(726,52,'活動記録',23,ROSE,'text-anchor="end" letter-spacing="3"')
    chart += txt(32,100,f'{sum(hours)} commits   ·   {releases} releases incl. previews   ·   2 apps',25,SOFT)
    chart += txt(32,155,'Commits by hour',27,GOLD)+txt(726,155,'3-hour intervals  /  UTC',22,SOFT,'text-anchor="end"')
    chart += '<path d="M0 173 Q380 216 760 173" stroke="#997a84" fill="none" stroke-width="2"/>'
    for i,n in enumerate(hours):
        x = 68 + 89*i
        y = round(173 + 86*(x/760)*(1-x/760))
        color = '#b24560' if n else '#342c39'
        chart += f'<g transform="translate({x} {y})"><path d="M0 0V14" stroke="#d3ab9d" stroke-width="2"/>'
        if n:
            chart += f'<circle cy="46" r="52" opacity="{round(.25+.75*n/max(hours),2)}" fill="url(#halo)"/>'
        chart += f'<rect x="-29" y="12" width="58" height="66" rx="23" fill="{color}" stroke="#977484"/>'
        chart += '<path d="M-15 12H15M-15 78H15" stroke="#caa99d" stroke-width="5"/>'
        chart += txt(0,55,n,28,MILK if n else '#b4a8ba',center)+'</g>'
        chart += txt(x,314,f'{3*i:02}',23,SOFT,center)
    chart += txt(32,375,'Languages by code size',27,GOLD)
    top = languages.most_common(4)
    if len(languages)>4:
        top.append(('Other',sum(languages.values())-sum(n for _,n in top)))
    colors = [ROSE,'#c7b1ea',GOLD,'#f2edea','#a29ca7']
    offset = 32
    summary = []
    for i,(name,count) in enumerate(top):
        pct = count/sum(languages.values())
        width = 696*pct
        chart += f'<rect x="{offset:.2f}" y="397" width="{width:.2f}" height="15" fill="{colors[i]}"/>'
        offset += width
        x,y = 40+(i%2)*354,455+(i//2)*40
        chart += f'<circle cx="{x}" cy="{y-8}" r="7" fill="{colors[i]}"/>'
        label = f'{name}   {pct:.1%}'
        chart += txt(x+22,y,label,25)
        summary.append(label)
    write('activity.svg',760,565,f'{sum(hours)} commits, {releases} releases. '+', '.join(summary),chart)


if __name__ == '__main__':
    render(*collect())
