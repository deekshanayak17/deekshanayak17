import json, os, sys, textwrap

OUT = sys.argv[1]
THEME = os.environ.get('THEME', 'dark')
A = os.path.join(OUT, 'assets', THEME)
for d in ['', 'badges', 'sections', 'cards']:
    os.makedirs(os.path.join(A, d), exist_ok=True)

ICONS = json.load(open(os.path.join(os.path.dirname(__file__), 'icons.json')))

if THEME == 'light':
    BG, CARD, CARD2, BORDER = '#ffffff', '#f6f8fa', '#ffffff', '#d0d7de'
    TEXT, MUTED, DIM = '#1f2328', '#59636e', '#818b98'
    T, S, L = '#0d9488', '#0284c7', '#4d7c0f'
else:
    BG, CARD, CARD2, BORDER = '#0d1117', '#161b22', '#11161d', '#30363d'
    TEXT, MUTED, DIM = '#e6edf3', '#8b949e', '#6e7681'
    T, S, L = '#2dd4bf', '#38bdf8', '#a3e635'
SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'Fira Code', 'JetBrains Mono', 'SFMono-Regular', Consolas, 'Courier New', monospace"


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def lum(hexs):
    r, g, b = (int(hexs[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


OVERRIDE = {'django': '44B78B', 'openjdk': 'F89820', 'kalilinux': '6FA0C2'}


def icol(slug):
    h = OVERRIDE.get(slug, ICONS[slug]['hex'])
    if THEME == 'light':
        return '#' + (h if lum(h) < 0.8 else '1F2328')
    return '#' + (h if lum(h) > 0.22 else 'E6EDF3')


def icon(slug, x, y, size, color=None):
    sc = size / 24
    c = color or icol(slug)
    return f'<g transform="translate({x} {y}) scale({sc})"><path fill="{c}" d="{ICONS[slug]["path"]}"/></g>'


def svg(w, h, body, label, extra_style=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}" fill="none">\n<style>\n'
            f'.sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}\n'
            f'@keyframes up{{from{{opacity:0}}to{{opacity:1}}}}\n'
            f'@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}\n'
            f'@keyframes flow{{to{{stroke-dashoffset:-20}}}}\n.flow{{animation:flow 1s linear infinite}}\n{extra_style}</style>\n{body}\n</svg>\n')


def tw(s, size, mono=False, bold=False):
    k = 0.6 if mono else (0.58 if bold else 0.54)
    return len(s) * size * k


def wrap(s, n):
    return textwrap.wrap(s, n)


def write(rel, content):
    with open(os.path.join(A, rel), 'w') as f:
        f.write(content)


# ---------------------------------------------------------------- badges
def badge(name, slug, label, value, accent):
    w = int(58 + max(tw(label, 10, bold=True), tw(value, 13, bold=True)) + 22)
    h = 48
    body = f'''<defs><linearGradient id="b" x1="0" x2="1"><stop offset="0" stop-color="{accent}" stop-opacity=".22"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></linearGradient></defs>
<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="12" fill="{CARD}" stroke="{accent}" stroke-opacity=".45" stroke-width="1.5"/>
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="11" fill="url(#b)"/>
<rect x="9" y="9" width="30" height="30" rx="8" fill="{accent}" fill-opacity=".16"/>
{icon(slug, 15, 15, 18, accent)}
<text x="50" y="20" class="sans" font-size="10" font-weight="700" letter-spacing="1.2" fill="{MUTED}">{esc(label.upper())}</text>
<text x="50" y="36" class="sans" font-size="13.5" font-weight="700" fill="{TEXT}">{esc(value)}</text>'''
    write(f'badges/{name}.svg', svg(w, h, body, f'{label}: {value}'))


# globe glyph for website badge (no brand icon)
ICONS['globe'] = {'hex': '2DD4BF', 'path': 'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.93 6h-2.95a15.6 15.6 0 0 0-1.38-3.56A8.03 8.03 0 0 1 18.93 8zM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96zM4.26 14a8.2 8.2 0 0 1 0-4h3.38a16.5 16.5 0 0 0 0 4H4.26zm.81 2h2.95c.32 1.25.78 2.45 1.38 3.56A7.99 7.99 0 0 1 5.07 16zm2.95-8H5.07a7.99 7.99 0 0 1 4.33-3.56A15.6 15.6 0 0 0 8.02 8zM12 19.96c-.83-1.2-1.48-2.53-1.91-3.96h3.82c-.43 1.43-1.08 2.76-1.91 3.96zM14.34 14H9.66a14.7 14.7 0 0 1 0-4h4.68a14.7 14.7 0 0 1 0 4zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95a8.03 8.03 0 0 1-4.33 3.56zM16.36 14a16.5 16.5 0 0 0 0-4h3.38a8.2 8.2 0 0 1 0 4h-3.38z'}
ICONS['mail'] = {'hex': 'A3E635', 'path': 'M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm9 7.2L4.3 7H4v.6l8 5.4 8-5.4V7h-.3L12 12.2z'}

badge('linkedin', 'linkedin', 'LinkedIn', 'deeksha-nayak', S)
badge('email', 'mail', 'Email', 'deekshanayak10@gmail.com', L)
badge('github', 'github', 'GitHub', '@deekshanayak17', T)

# ---------------------------------------------------------------- section headers
GLYPH = {
    'about': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
    'stack': '<path d="M12 2 2 7l10 5 10-5z"/><path d="M2 12l10 5 10-5"/><path d="M2 17l10 5 10-5"/>',
    'projects': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M12 15h5"/>',
    'learning': '<path d="M4 19.5V5a2 2 0 0 1 2-2h14v15H6a2 2 0 0 0-2 2z"/><path d="M8 7h8M8 11h6"/>',
    'experience': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
    'stats': '<path d="M4 20V11M10 20V4M16 20v-8M21 20H3"/>',
    'connect': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
}


def section(key, title, comment, accent):
    w, h = 900, 62
    tx = 64
    tlen = tw(title, 22, bold=True)
    line_x = tx + tlen + 18
    body = f'''<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></linearGradient></defs>
<rect x="4" y="11" width="40" height="40" rx="11" fill="{accent}" fill-opacity=".14" stroke="{accent}" stroke-opacity=".5"/>
<g transform="translate(12 19)" stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none">{GLYPH[key]}</g>
<text x="{tx}" y="38" class="sans" font-size="22" font-weight="700" fill="{TEXT}">{esc(title)}</text>
<rect x="{line_x:.0f}" y="30" width="{max(40, 900-line_x-tw(comment,12,mono=True)-24):.0f}" height="2" rx="1" fill="url(#g)" opacity=".7"/>
<text x="896" y="35" text-anchor="end" class="mono" font-size="12" fill="{DIM}">{esc(comment)}</text>'''
    write(f'sections/{key}.svg', svg(w, h, body, title))


section('about', 'About Me', '# cat deeksha.yaml', T)
section('stack', 'Tech Stack', '# tools I ship with', S)
section('projects', 'Featured Projects', '# built on AWS', L)
section('learning', 'DevOps Learning Log', '# git log --learning', T)
section('experience', 'Experience', '# kubectl get jobs', S)
section('stats', 'GitHub Stats', '# watch -n 1 commits', L)
section('connect', "Let's Connect", '# ping deeksha', T)

# ---------------------------------------------------------------- about terminal
Y = [
    (0, '#', 'deeksha.yaml', 'comment', ''),
    (0, 'apiVersion', 'human/v1', 'str', ''),
    (0, 'kind', 'Engineer', 'str', ''),
    (0, 'metadata', '', 'none', ''),
    (1, 'name', 'Deeksha Nayak', 'str', ''),
    (1, 'location', 'Karnataka, India', 'str', ''),
    (0, 'spec', '', 'none', ''),
    (1, 'role', 'IT Infrastructure', 'str', 'Elogixa · since Nov 2024'),
    (1, 'certified', 'AWS SAA · Aug 2026', 'str', ''),
    (1, 'education', 'BCA · 2024 · CGPA 9.16', 'str', ''),
    (1, 'doing', '', 'none', ''),
    (2, '-', 'Entra ID user lifecycle and MFA', 'item', ''),
    (2, '-', 'Microsoft 365 licence management', 'item', ''),
    (2, '-', 'Groups, access and device records', 'item', ''),
    (1, 'networking', '[VPC, Subnets, CIDR, NAT]', 'list', ''),
    (1, 'building', '[AWS, Docker, Jenkins, Kubernetes]', 'list', ''),
    (1, 'goal', '[AWS Cloud, DevOps]', 'list', ''),
    (0, 'status', '', 'none', ''),
    (1, 'phase', 'Transitioning to Cloud & DevOps', 'ok', ''),
]
lh, top = 25, 62
H = top + len(Y) * lh + 26
rows = []
for i, (ind, k, v, kind, com) in enumerate(Y):
    y = top + i * lh + 17
    x = 68 + ind * 26
    delay = 0.08 * i
    ln = f'<text x="42" y="{y}" text-anchor="end" class="mono" font-size="13" fill="{DIM}">{i+1}</text>'
    if kind == 'comment':
        line = f'<tspan fill="{DIM}"># {esc(v)}</tspan>'
    elif kind == 'item':
        line = f'<tspan fill="{T}">- </tspan><tspan fill="{L}">{esc(v)}</tspan>'
    else:
        line = f'<tspan fill="{S}">{esc(k)}</tspan><tspan fill="{MUTED}">:</tspan>'
        if kind == 'str':
            line += f' <tspan fill="{L}">{esc(v)}</tspan>'
        elif kind == 'list':
            line += f' <tspan fill="{TEXT}">{esc(v)}</tspan>'
        elif kind == 'ok':
            line += f' <tspan fill="{L}">{esc(v)}</tspan> <tspan fill="{T}">●</tspan>'
        if com:
            line += f'  <tspan fill="{DIM}"># {esc(com)}</tspan>'
    rows.append(f'<g class="in" style="animation-delay:{delay:.2f}s">{ln}<text x="{x}" y="{y}" class="mono" font-size="15">{line}</text></g>')

# right-hand status panel
px = 650
panel = f'''<rect x="{px}" y="74" width="226" height="196" rx="12" fill="{CARD2}" stroke="{BORDER}"/>
<text x="{px+18}" y="102" class="mono" font-size="11" letter-spacing="1" fill="{DIM}">SYSTEM STATUS</text>
<circle cx="{px+24}" cy="130" r="5" fill="{L}" style="animation:pulse 2s infinite"/>
<text x="{px+38}" y="135" class="sans" font-size="14" font-weight="600" fill="{TEXT}">AWS Certified</text>
<text x="{px+18}" y="166" class="mono" font-size="12" fill="{MUTED}">role</text><text x="{px+208}" y="166" text-anchor="end" class="mono" font-size="12" fill="{TEXT}">Cloud · DevOps</text>
<text x="{px+18}" y="190" class="mono" font-size="12" fill="{MUTED}">cert</text><text x="{px+208}" y="190" text-anchor="end" class="mono" font-size="12" fill="{L}">SAA ● 2026</text>
<text x="{px+18}" y="214" class="mono" font-size="12" fill="{MUTED}">exp</text><text x="{px+208}" y="214" text-anchor="end" class="mono" font-size="12" fill="{TEXT}">2 years</text>
<text x="{px+18}" y="238" class="mono" font-size="12" fill="{MUTED}">based</text><text x="{px+208}" y="238" text-anchor="end" class="mono" font-size="12" fill="{TEXT}">Karnataka, IN</text>'''
body = f'''<rect x=".75" y=".75" width="898.5" height="{H-1.5}" rx="14" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>
<path d="M1.5 40V15A13.5 13.5 0 0 1 15 1.5h870A13.5 13.5 0 0 1 898.5 15v25z" fill="{CARD}"/>
<circle cx="24" cy="21" r="6" fill="#ff5f56"/><circle cx="44" cy="21" r="6" fill="#ffbd2e"/><circle cx="64" cy="21" r="6" fill="#27c93f"/>
<text x="450" y="26" text-anchor="middle" class="mono" font-size="12.5" fill="{MUTED}">deeksha.yaml — vim</text>
<rect x="52" y="{top-6}" width="1" height="{len(Y)*lh+8}" fill="{BORDER}"/>
{"".join(rows)}
{panel}'''
write('about.svg', svg(900, H, body, 'About Deeksha Nayak'))

# ---------------------------------------------------------------- tech stack
GROUPS = [
    ('AWS Core', T, [('amazonec2', 'EC2'), ('cloud', 'EBS'), ('amazons3', 'S3'), ('amazonrds', 'RDS'), ('cloud', 'Auto Scaling'), ('awselasticloadbalancing', 'ELB')]),
    ('AWS Network', S, [('cloud', 'VPC'), ('amazonroute53', 'Route 53'), ('cloud', 'CloudFront'), ('amazoniam', 'IAM'), ('amazoncloudwatch', 'CloudWatch'), ('cloud', 'CloudTrail')]),
    ('DevOps', L, [('linux', 'Linux'), ('git', 'Git'), ('github', 'GitHub'), ('docker', 'Docker'), ('jenkins', 'Jenkins'), ('kubernetes', 'Kubernetes'), ('docker', 'Docker Hub')]),
    ('IT & Operations', S, [('entra', 'Entra ID'), ('m365', 'Microsoft 365'), ('itsm', 'ManageEngine*'), ('itsm', 'ITSM*')]),
]
TW, TH, GAP, LX = 94, 92, 10, 176
rowh = TH + 22
H = 44 + len(GROUPS) * rowh
parts = []
n = 0
for gi, (gname, gc, items) in enumerate(GROUPS):
    gy = 18 + gi * rowh
    parts.append(f'<g class="in" style="animation-delay:{gi*0.15:.2f}s"><rect x="0" y="{gy+TH/2-14}" width="4" height="28" rx="2" fill="{gc}"/>'
                 f'<text x="16" y="{gy+TH/2-2}" class="sans" font-size="15" font-weight="700" fill="{TEXT}">{esc(gname)}</text>'
                 f'<text x="16" y="{gy+TH/2+16}" class="mono" font-size="11" fill="{DIM}">{len(items)} tools</text></g>')
    for ti, (slug, name) in enumerate(items):
        x = LX + ti * (TW + GAP)
        c = icol(slug)
        d = 0.15 * gi + 0.05 * ti
        nm = name if len(name) <= 14 else name[:13] + '…'
        parts.append(f'''<g class="in" style="animation-delay:{d:.2f}s">
<rect x="{x+.5}" y="{gy+.5}" width="{TW-1}" height="{TH-1}" rx="14" fill="{CARD}" stroke="{BORDER}"/>
<rect x="{x+18}" y="{gy+.5}" width="{TW-36}" height="2" rx="1" fill="{c}" opacity=".85"/>
<circle cx="{x+TW/2}" cy="{gy+36}" r="24" fill="{c}" fill-opacity=".09"/>
{icon(slug, x+TW/2-15, gy+21, 30)}
<text x="{x+TW/2}" y="{gy+78}" text-anchor="middle" class="sans" font-size="11.5" font-weight="600" fill="{TEXT}">{esc(nm)}</text></g>''')
parts.append(f'<text x="896" y="{H-8}" text-anchor="end" class="mono" font-size="11" fill="{DIM}">* familiarity</text>')
write('stack.svg', svg(900, H, '\n'.join(parts), 'Tech stack'))


# ---------------------------------------------------------------- project cards
def chip(x, y, text, c):
    w = tw(text, 11.5, mono=True) + 18
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="24" rx="12" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".35"/>'
            f'<text x="{x+w/2:.0f}" y="{y+16}" text-anchor="middle" class="mono" font-size="11.5" fill="{c}">{esc(text)}</text>', w)


def project(name, w, h, title, kicker, desc, tags, accent, slug_or_glyph, link, live=False, chars=60):
    p = []
    p.append(f'<defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{accent}" stop-opacity=".16"/><stop offset=".55" stop-color="{accent}" stop-opacity="0"/></linearGradient></defs>')
    p.append(f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="16" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    p.append(f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="15" fill="url(#gl)"/>')
    p.append(f'<rect x="24" y="24" width="52" height="52" rx="14" fill="{accent}" fill-opacity=".15" stroke="{accent}" stroke-opacity=".4"/>')
    if slug_or_glyph in ICONS:
        p.append(icon(slug_or_glyph, 37, 37, 26, accent))
    else:
        p.append(f'<g transform="translate(36 36)" stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none">{slug_or_glyph}</g>')
    p.append(f'<text x="92" y="46" class="sans" font-size="21" font-weight="700" fill="{TEXT}">{esc(title)}</text>')
    p.append(f'<text x="92" y="68" class="mono" font-size="12" fill="{MUTED}">{esc(kicker)}</text>')
    if live:
        p.append(f'<rect x="{w-104}" y="26" width="80" height="26" rx="13" fill="{L}" fill-opacity=".12" stroke="{L}" stroke-opacity=".45"/>'
                 f'<circle cx="{w-88}" cy="39" r="4.5" fill="{L}" style="animation:pulse 1.6s infinite"/>'
                 f'<text x="{w-76}" y="43.5" class="mono" font-size="11.5" font-weight="700" fill="{L}">LIVE</text>')
    y = 104
    for ln in wrap(desc, chars):
        p.append(f'<text x="24" y="{y}" class="sans" font-size="14" fill="{TEXT}" fill-opacity=".86">{esc(ln)}</text>')
        y += 21
    x = 24
    cy = h - 44
    for t in tags:
        s, cw = chip(x, cy, t, accent)
        p.append(s)
        x += cw + 8
    p.append(f'<text x="{w-24}" y="{h-26}" text-anchor="end" class="mono" font-size="12" fill="{accent}">{esc(link)} ↗</text>')
    write(f'cards/{name}.svg', svg(w, h, '\n'.join(p), title))


def wide(name, title, kicker, desc, label, nodes, tags, c):
    W, H = 900, 330
    p = [f'<defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c}" stop-opacity=".16"/><stop offset=".6" stop-color="{c}" stop-opacity="0"/></linearGradient></defs>',
         f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="16" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>',
         f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="15" fill="url(#gl)"/>',
         f'<rect x="24" y="24" width="52" height="52" rx="14" fill="{c}" fill-opacity=".15" stroke="{c}" stroke-opacity=".4"/>',
         icon(nodes[0][0], 37, 37, 26, c),
         f'<text x="92" y="46" class="sans" font-size="21" font-weight="700" fill="{TEXT}">{esc(title)}</text>',
         f'<text x="92" y="68" class="mono" font-size="12" fill="{MUTED}">{esc(kicker)}</text>']
    y = 106
    for ln in wrap(desc, 112):
        p.append(f'<text x="24" y="{y}" class="sans" font-size="14" fill="{TEXT}" fill-opacity=".86">{esc(ln)}</text>')
        y += 21
    p.append(f'<text x="24" y="188" class="mono" font-size="11" letter-spacing="1" fill="{DIM}">{label}</text>')
    nw, gap, ny = 104, 20, 200
    for i, (slug, lab) in enumerate(nodes):
        x = 24 + i * (nw + gap)
        p.append(f'<rect x="{x+.5}" y="{ny+.5}" width="{nw-1}" height="51" rx="11" fill="{BG}" stroke="{BORDER}"/>')
        p.append(icon(slug, x + 8, ny + 16, 20))
        p.append(f'<text x="{x+33}" y="{ny+30.5}" class="sans" font-size="11" font-weight="600" fill="{TEXT}">{esc(lab)}</text>')
        if i < len(nodes) - 1:
            ax = x + nw
            p.append(f'<path class="flow" d="M{ax+2} {ny+26}H{ax+gap-2}" stroke="{c}" stroke-width="2" stroke-dasharray="4 6" stroke-linecap="round"/>')
    x = 24
    for t in tags:
        s, cw = chip(x, H - 50, t, c)
        p.append(s)
        x += cw + 8
    write(f'cards/{name}.svg', svg(W, H, '\n'.join(p), title))


wide('three-tier', 'AWS Three-Tier Web Application', 'Highly available · multiple Availability Zones',
     'Designed and deployed a highly available three-tier application on AWS. Configured the VPC, subnets, load balancer, Auto Scaling, NGINX and database services.',
     'ARCHITECTURE', [('amazonroute53', 'Route 53'), ('cloud', 'CloudFront'), ('awselasticloadbalancing', 'ALB'), ('cloud', 'Scaling'), ('amazonec2', 'EC2'), ('nginx', 'NGINX'), ('mysql', 'MySQL')],
     ['AWS', 'VPC', 'ALB', 'Auto Scaling', 'NGINX', 'MySQL'], T)

wide('cicd', 'CI/CD Pipeline Automation', 'Django notes app · GitHub to Kubernetes',
     'Automated the CI/CD pipeline for an existing Django notes app using GitHub and Jenkins. Containerized it with Docker and deployed it using Kubernetes.',
     'DEPLOY PIPELINE', [('git', 'git push'), ('github', 'GitHub'), ('jenkins', 'Jenkins'), ('docker', 'Docker'), ('docker', 'Docker Hub'), ('kubernetes', 'Kubernetes')],
     ['AWS', 'Git', 'Jenkins', 'Docker', 'Kubernetes'], S)


# ---------------------------------------------------------------- learning repo cards
def repo(name, w, h, title, desc, lang, lcol, accent):
    p = [f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>',
         f'<rect x="20" y=".75" width="{w-40}" height="2.5" rx="1" fill="{accent}" opacity=".8"/>',
         icon('github', 20, 22, 18, MUTED),
         f'<text x="46" y="37" class="sans" font-size="14.5" font-weight="700" fill="{S}">{esc(title)}</text>']
    y = 66
    for ln in wrap(desc, 34):
        p.append(f'<text x="20" y="{y}" class="sans" font-size="13" fill="{MUTED}">{esc(ln)}</text>')
        y += 19
    p.append(f'<circle cx="26" cy="{h-24}" r="6" fill="{lcol}"/><text x="38" y="{h-19.5}" class="sans" font-size="12.5" fill="{TEXT}">{esc(lang)}</text>')
    p.append(f'<text x="{w-20}" y="{h-19.5}" text-anchor="end" class="mono" font-size="11.5" fill="{DIM}">fork</text>')
    write(f'cards/{name}.svg', svg(w, h, '\n'.join(p), title))


repo('repo-linux', 292, 140, 'Linux', 'Linux learning and reference.', 'Linux', '#89e051', T)
repo('repo-notes', 292, 140, 'django-notes-app-project', 'Notes app used for CI/CD practice.', 'Django', '#3572A5', S)
repo('repo-k8s', 292, 140, 'kubeadm cluster guide', 'Kubernetes v1.30.2 cluster setup on Ubuntu 22.04.', 'Kubernetes', '#326CE5', L)

# ---------------------------------------------------------------- experience timeline
EXP = [
    ('IT Infrastructure', 'Elogixa Technology India', 'Nov 2024 – Present', 'Entra ID and Microsoft 365 administration, access management and data centre deployment support.', T),
    ('AWS & DevOps Internship', 'MicroDegree', 'Jul 2026', 'Internship program on AWS and DevOps, completed with certificate.', S),
    ('BCA', 'Sri Bhuvanendra College, Karkala', '2021 – 2024', 'Bachelor of Computer Applications · CGPA 9.16/10', L),
]
eh = 104
H = 20 + len(EXP) * eh
p = [f'<defs><linearGradient id="tl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{T}"/><stop offset=".5" stop-color="{S}"/><stop offset="1" stop-color="{L}" stop-opacity=".2"/></linearGradient></defs>',
     f'<rect x="21" y="30" width="2" height="{H-60}" rx="1" fill="url(#tl)"/>']
for i, (role, co, dates, desc, c) in enumerate(EXP):
    y = 10 + i * eh
    p.append(f'<g class="in" style="animation-delay:{i*0.2:.1f}s">')
    p.append(f'<circle cx="22" cy="{y+28}" r="11" fill="{c}" fill-opacity=".15"/><circle cx="22" cy="{y+28}" r="5.5" fill="{c}"/>')
    p.append(f'<rect x="48.75" y="{y+.75}" width="850.5" height="{eh-14.5}" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    p.append(f'<text x="70" y="{y+32}" class="sans" font-size="17" font-weight="700" fill="{TEXT}">{esc(role)}</text>')
    p.append(f'<text x="{70+tw(role,17,bold=True)+12:.0f}" y="{y+32}" class="sans" font-size="14" fill="{c}">@ {esc(co)}</text>')
    dw = tw(dates, 11.5, mono=True) + 20
    p.append(f'<rect x="{878-dw:.0f}" y="{y+15}" width="{dw:.0f}" height="24" rx="12" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".35"/>'
             f'<text x="{878-dw/2:.0f}" y="{y+31}" text-anchor="middle" class="mono" font-size="11.5" fill="{c}">{esc(dates)}</text>')
    p.append(f'<text x="70" y="{y+62}" class="sans" font-size="14" fill="{MUTED}">{esc(desc)}</text></g>')
write('experience.svg', svg(900, H, '\n'.join(p), 'Experience'))

# ---------------------------------------------------------------- CTA banner
cta = f'''<defs><linearGradient id="c" x1="0" x2="1"><stop offset="0" stop-color="{T}" stop-opacity=".18"/><stop offset=".5" stop-color="{S}" stop-opacity=".10"/><stop offset="1" stop-color="{L}" stop-opacity=".18"/></linearGradient></defs>
<rect x=".75" y=".75" width="898.5" height="128.5" rx="16" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>
<rect x="1.5" y="1.5" width="897" height="127" rx="15" fill="url(#c)"/>
<text x="450" y="54" text-anchor="middle" class="sans" font-size="22" font-weight="700" fill="{TEXT}">Hiring for Cloud or DevOps?</text>
<text x="450" y="84" text-anchor="middle" class="sans" font-size="15" fill="{MUTED}">AWS Certified Solutions Architect – Associate · 2 years in IT Infrastructure</text>
<circle cx="338" cy="107" r="4.5" fill="{L}" style="animation:pulse 1.6s infinite"/>
<text x="350" y="111.5" class="mono" font-size="12.5" fill="{L}">$ ./reach-out.sh  →  email me</text>'''
write('cta.svg', svg(900, 130, cta, 'Hiring for DevOps or Cloud?'))
print('done')
