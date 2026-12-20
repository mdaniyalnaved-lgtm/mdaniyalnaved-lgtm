"""Refresh an SVG from GitHub's public data. Uses only the Python standard library."""
from datetime import date, datetime, timezone
import json
import os
import urllib.request
from urllib.error import HTTPError, URLError
from design import ROOT, svg, rect, t, line, write, BG, PANEL, LINE, MINT, PALE, MUTED, PURPLE, GOLD

USER = 'mdaniyalnaved-lgtm'
FEATURED = ('Recall', 'SiteDoctor')
API = 'https://api.github.com'


def request(path, token=None, payload=None):
    headers = {'Accept':'application/vnd.github+json', 'User-Agent':'DANIYAL.OS-profile', 'X-GitHub-Api-Version':'2022-11-28'}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    if payload is not None:
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(API + path, data=json.dumps(payload).encode() if payload is not None else None, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as response:
        return json.load(response)


def collect(token):
    profile = request('/users/'+USER, token)
    repos = {name: request('/repos/'+USER+'/'+name, token) for name in FEATURED}
    # Counts are from public featured repositories only; no private data is requested.
    stats = {'public_repos':profile['public_repos'], 'followers':profile['followers'],
             'featured_stars':sum(r['stargazers_count'] for r in repos.values()),
             'updated':datetime.now(timezone.utc).date().isoformat(), 'weeks':None}
    # A repository-scoped token may not permit GraphQL user contribution data.
    # Keep the REST telemetry useful even when this optional request is unavailable.
    if token:
        try:
            response = request('/graphql', token, {'query':'''query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount weekday}}}}}}''','variables':{'login':USER}})
            calendar = response['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
            if isinstance(calendar,list) and calendar:
                stats['weeks'] = calendar[-13:]
        except (HTTPError, URLError, TimeoutError, ValueError, KeyError, TypeError, OSError):
            print('Optional contribution data is unavailable; REST telemetry will still be updated.')
    return stats


def iso_block(x,y,h,accent):
    # Projection with 12 x 6 diamonds and three visible faces.
    return (f'<path d="M{x} {y-h}l12 6-12 6-12-6z" fill="{accent}"/>'
            +f'<path d="M{x-12} {y+6-h}l12 6v{h}l-12-6z" fill="#235448"/>'
            +f'<path d="M{x} {y+12-h}l12-6v{h}l-12 6z" fill="#316e5c"/>')


def render(data=None):
    data = data or {}
    b = rect(16,16,868,35,'#111d25',LINE,7)
    b += t(30,39,'SYSTEM TELEMETRY / GITHUB',13,MINT,700,True)
    b += t(868,39,'UTC '+str(data.get('updated','AWAITING SYNC')),11,MUTED,500,True,'text-anchor="end"')
    for i,(key,label,c) in enumerate([('public_repos','PUBLIC REPOS',MINT),('followers','FOLLOWERS',PURPLE),('featured_stars','FEATURED STARS',GOLD)]):
        y=65+i*62
        b+=rect(16,y,272,54,PANEL,LINE,8)
        b+=t(30,y+32,label,12,MUTED,600,True)+t(273,y+36,data.get(key,'—'),25,c,700,True,'text-anchor="end"')
    b+=rect(300,65,584,178,'#101c25',LINE,8)
    b+=t(316,87,'CONTRIBUTION CITY',12,MINT,700,True)
    weeks=data.get('weeks')
    if weeks:
        days=[d for week in weeks for d in week.get('contributionDays',[]) if 0 <= int(d.get('weekday',-1)) < 7]
        max_count=max((int(d['contributionCount']) for d in days),default=0)
        total=sum(int(d['contributionCount']) for d in days)
        # Back-to-front render order along depth; weekdays are automatically aligned.
        blocks=[]
        for i,week in enumerate(weeks):
            for day in week.get('contributionDays',[]):
                j=int(day['weekday']); n=int(day['contributionCount'])
                if 0<=j<7:
                    x=346+29*i+15*(6-j); y=152+3.5*i+6*(j-3)
                    height=2+round(35*(n/max_count)**.65) if max_count else 2
                    color='#25463f' if n==0 else ('#83ffce' if n/max_count>.6 else '#49b891' if n/max_count>.25 else '#327b67')
                    blocks.append((y,iso_block(x,y,height,color)))
        b+=''.join(block for _,block in sorted(blocks,key=lambda z:z[0]))
        b+=t(868,87,f'{total} contributions',12,PALE,600,True,'text-anchor="end"')
        b+=t(316,231,'Last 13 calendar weeks / latest week may be partial',11,MUTED,400,True)
    else:
        # Zero is not substituted for missing records; no invented activity bars.
        for i in range(10):
            for j in range(5):
                x=365+29*i+16*j; y=124+5*i+9*(4-j)
                b+=f'<path d="M{x} {y}l10 5-10 5-10-5z" fill="none" stroke="#2d4a4d" stroke-width=".8"/>'
        b+=rect(365,131,456,53,'#0b1118','#345056',7)
        b+=t(593,152,'CALENDAR OFFLINE',14,MUTED,700,True,'text-anchor="middle"')
        b+=t(593,172,'Needs a successful GitHub calendar response.',12,PALE,400,False,'text-anchor="middle"')
        b+=t(316,231,'No synthetic activity displayed.',11,MUTED,400,True)
    b+=t(17,268,'Source: GitHub API  ·  Stars: Recall + SiteDoctor only',11,MUTED,400,True)
    return svg(900,282,'GitHub system telemetry','Public repositories: '+str(data.get('public_repos','unavailable'))+'; followers: '+str(data.get('followers','unavailable'))+'; featured project stars: '+str(data.get('featured_stars','unavailable'))+'; contribution calendar '+('available' if weeks else 'unavailable')+'.',b)


def main():
    token=os.environ.get('GITHUB_TOKEN')
    try:
        data=collect(token)
    except (HTTPError, URLError, TimeoutError, ValueError, KeyError, TypeError, OSError) as exc:
        # Do not print headers or credentials, and retain the last successful SVG.
        raise SystemExit('Public GitHub telemetry refresh failed ('+type(exc).__name__+'); previous asset unchanged.')
    write('telemetry.svg',render(data))
    print('Updated assets/telemetry.svg')

if __name__=='__main__': main()
