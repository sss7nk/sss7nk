"""Public, anonymous API reads only. Store totals and a calendar, never raw API data."""
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
import re
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from art import write, txt, GOLD, MILK, ROSE, SOFT

PROJECTS = ('SenkifyMH', 'Telegram-Wrapped')


def public(path):
    req = Request('https://api.github.com/' + path,
                  headers={'User-Agent':'sss7nk-profile', 'Accept':'application/vnd.github+json'})
    with urlopen(req, timeout=20) as res:
        if res.url != req.full_url:
            raise ValueError('Check the project URL')
        return json.load(res)


def pages(path):
    for page in range(1, 21):
        items = public(f'{path}&per_page=100&page={page}')
        if not isinstance(items, list):
            raise ValueError('Missing page')
        yield from items
        if len(items) < 100:
            return
    raise ValueError('Unexpected page count')


def account(today):
    # Fifteen Monday-first weeks including the current week.
    start = today - timedelta(days=14*7+today.weekday())
    counts = Counter()
    repos = 0
    for repo in pages('users/sss7nk/repos?type=owner&sort=full_name'):
        if (repo['visibility'] != 'public' or repo['private'] or
                repo['owner']['login'] != 'sss7nk' or repo['fork']):
            continue
        name = repo['name']
        if not re.fullmatch(r'[A-Za-z0-9_.-]+', name) or name in ('.','..'):
            raise ValueError('Invalid repository name')
        repos += 1
        try:
            path = f'repos/sss7nk/{name}/commits?author=sss7nk&since={start}T00:00:00Z'
            for item in pages(path):
                if (item.get('author') or {}).get('login') != 'sss7nk':
                    continue
                day = datetime.strptime(item['commit']['author']['date'], '%Y-%m-%dT%H:%M:%SZ').date()
                if start <= day <= today:
                    counts[day] += 1
        except HTTPError as err:
            if err.code != 409 or repo['size'] != 0:
                raise
    if not repos:
        raise ValueError('Incomplete public repository list')
    # Keep a whole-week grid so the bot never commits a daily timestamp.
    return start,counts,repos,start+timedelta(days=104)


def calendar(start,counts,repos,end):
    span = f'{start:%d %b} – {end:%d %b %Y}'
    mid = 'text-anchor="middle"'
    right = 'text-anchor="end"'
    art = txt(32,57,'Public GitHub activity',49,MILK,'class="title"')
    art += txt(726,51,'活動暦',24,ROSE,right+' letter-spacing="3"')
    art += txt(32,97,'Owned repositories · no forks',23,SOFT)
    art += txt(726,97,span,23,GOLD,right)
    for i,(n,word) in enumerate([(repos,'Repositories'),(len(counts),'Active days'),(sum(counts.values()),'My commits')]):
        x = 145+i*235
        art += txt(x,165,n,54,MILK,mid+' class="title"')+txt(x,200,word,24,SOFT,mid)
    art += '<path d="M32 225H728" stroke="#705668"/>'
    art += '<defs><pattern id="day" width="40" height="34" patternUnits="userSpaceOnUse"><rect x="7" y="4" width="26" height="26" rx="8" fill="#514454"/></pattern></defs>'
    art += '<g transform="translate(113 284)"><rect width="600" height="238" fill="url(#day)"/>'
    for i,day in enumerate(['Mon','','Wed','','Fri','','Sun']):
        if day:
            art += txt(-15,25+34*i,day,22,SOFT,right)
    # Label the month that owns most of the week, using Thursday as the midpoint.
    # A single partial column at the left must not hide the next full month.
    weeks = [start+timedelta(weeks=i,days=3) for i in range(15)]
    for i,date in enumerate(weeks):
        if i and date.month == weeks[i-1].month:
            continue
        if i == 0 and date.month != weeks[1].month:
            continue
        art += txt(40*i,-18,date.strftime('%b'),22,SOFT)
    art += '</g>'
    colors = ['#514454','#b97089','#ed9bb0','#ffe2c8']
    for day,n in sorted(counts.items()):
        x = 133+40*((day-start).days//7)
        y = 301+34*day.weekday()
        color = colors[1+(n>=3)+(n>=6)]
        art += f'<g transform="translate({x} {y})"><title>{day} · {n}</title>'
        if n>=3:
            art += '<circle class="glow" r="32" fill="url(#halo)"/>'
        art += f'<g fill="{color}">'
        art += ''.join(f'<path transform="rotate({a})" d="M0 1Q-11-9-3-15L0-12 3-15Q11-9 0 1"/>' for a in range(0,360,72))
        art += '</g><circle r="3" fill="#613447"/></g>'
    art += txt(32,572,'Commits per day · UTC',23,GOLD)
    for i,label in enumerate(['0','1–2','3–5','6+']):
        x = 389+88*i
        art += f'<circle cx="{x}" cy="564" r="10" fill="{colors[i]}"/>'+txt(x+17,572,label,22,SOFT)
    return art


def collect():
    if not PROJECTS or len(PROJECTS) != len(set(PROJECTS)):
        raise ValueError('Select distinct public projects')
    languages = Counter()
    hours = [0]*8
    releases = 0
    for name in PROJECTS:
        if not re.fullmatch(r'[A-Za-z0-9_.-]+', name) or name in ('.','..','sss7nk'):
            raise ValueError('Check project name')
        path = 'repos/sss7nk/'+name
        repo = public(path)
        if repo['visibility'] != 'public' or repo['full_name'] != 'sss7nk/'+name:
            raise ValueError('Check project visibility')
        sizes = public(path+'/languages')
        if not sizes:
            raise ValueError('Missing GitHub statistics')
        languages.update(sizes)
        for item in public(path+'/commits?per_page=100'):
            if (item.get('author') or {}).get('login') == 'sss7nk':
                hour = int(item['commit']['author']['date'][11:13])
                hours[hour//3] += 1
        releases += sum(not r['draft'] for r in public(path+'/releases?per_page=100'))
    return languages,hours,releases


def render(languages,hours,releases,overview):
    center = 'text-anchor="middle"'
    chart = txt(32,57,'Selected projects',49,MILK,'class="title"')
    chart += txt(726,52,'活動記録',23,ROSE,'text-anchor="end" letter-spacing="3"')
    units = 'app' if len(PROJECTS)==1 else 'apps'
    chart += txt(32,100,f'{sum(hours)} commits   ·   {releases} releases incl. previews   ·   {len(PROJECTS)} {units}',25,SOFT)
    chart += txt(32,155,'Commits by hour',27,GOLD)+txt(726,155,'3-hour intervals  /  UTC',22,SOFT,'text-anchor="end"')
    chart += '<path d="M0 173 Q380 216 760 173" stroke="#997a84" fill="none" stroke-width="2"/>'
    for i,n in enumerate(hours):
        x = 68 + 89*i
        y = round(173 + 86*(x/760)*(1-x/760))
        color = '#b24560' if n else '#342c39'
        chart += f'<g transform="translate({x} {y})"><path d="M0 0V14" stroke="#d3ab9d" stroke-width="2"/>'
        if n:
            chart += f'<circle class="lantern" style="animation-delay:-{i*1.3:.1f}s" cy="46" r="64" opacity="{round(.25+.75*n/max(hours),2)}" fill="url(#halo)"/>'
        chart += f'<rect x="-29" y="12" width="58" height="66" rx="23" fill="{color}" stroke="#977484"/>'
        if n:
            chart += f'<ellipse class="lantern" style="animation-delay:-{i*1.3:.1f}s" cy="43" rx="29" ry="31" fill="url(#halo)"/>'
        chart += '<path d="M-21 20Q0 24 21 20M-27 28Q0 33 27 28M-27 62Q0 57 27 62M-21 70Q0 66 21 70" fill="none" stroke="#31182c" opacity=".48" stroke-width="1.5"/>'
        chart += '<path d="M0 80v8m-3 5 3-7 3 7" fill="none" stroke="#dba88f" stroke-width="2"/>'
        chart += '<path d="M-15 12H15M-15 78H15" stroke="#caa99d" stroke-width="5"/>'
        chart += txt(0,55,n,28,MILK if n else '#b4a8ba',center)+'</g>'
        chart += txt(x,321,f'{3*i:02}',23,SOFT,center)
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
    body = calendar(*overview)
    body += '<path d="M0 607H760V617H0Z" fill="#130f19"/><path d="M370 612l10-7 10 7-10 7Z" fill="#d08a9c"/>'
    body += f'<g transform="translate(0 620)">{chart}</g>'
    title = f'{sum(overview[1].values())} public commits in the calendar. Selected apps · {sum(hours)} commits, {releases} releases. '
    write('activity.svg',760,1185,title+', '.join(summary),body)


if __name__ == '__main__':
    render(*collect(), account(datetime.now(timezone.utc).date()))
