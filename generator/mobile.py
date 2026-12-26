"""Narrow (420px) versions of the wide graphics, for phone screens. Run after build.py."""
import os, sys
src = open(os.path.join(os.path.dirname(__file__) or '.', 'build.py')).read()
# reuse colours, icons and helpers from build.py
exec(src.split('# ---------------------------------------------------------------- badges')[0]
     .replace("os.path.join(OUT, 'assets', THEME)", "os.path.join(OUT, 'assets', THEME + '-mobile')")
     .replace('os.path.dirname(__file__)', "os.path.dirname(__file__) or '.'"))
W = 420
cloud = 'M6.5 20a5.5 5.5 0 0 1-.9-10.9A7 7 0 0 1 19 10.5a4.8 4.8 0 0 1-.5 9.5z'


def t(x, y, s, size=15, fill=None, cls='sans', weight=400, anchor='start'):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill or TEXT}">{esc(s)}</text>'


def box(x, y, w, h, fill=None, r=14):
    return f'<rect x="{x+.75}" y="{y+.75}" width="{w-1.5}" height="{h-1.5}" rx="{r}" fill="{fill or CARD}" stroke="{BORDER}" stroke-width="1.5"/>'


def save(name, h, parts, label):
    write(name, svg(W, h, '\n'.join(parts), label))


# header
p = [box(0, 0, W, 250, BG)]
p += [f'<circle cx="{22+i*20}" cy="22" r="6" fill="{c}"/>' for i, c in enumerate(('#ff5f56', '#ffbd2e', '#27c93f'))]
for y, s, c in ((66, '$ whoami', TEXT), (92, 'Deeksha Nayak', L), (116, 'AWS Cloud & DevOps', L), (150, '$ cat certification.txt', TEXT),
                (176, '● AWS Certified Solutions', L), (200, '  Architect – Associate', L), (232, '$ echo "build. automate. scale."', T)):
    p.append(f'<text x="22" y="{y}" xml:space="preserve" class="mono" font-size="17" font-weight="600" fill="{c}">{esc(s)}</text>')
save('header.svg', 250, p, 'Deeksha Nayak, AWS Cloud and DevOps')

# section headings
for key, title in (('about', 'About Me'), ('stack', 'Tech Stack'), ('projects', 'Featured Projects'), ('learning', 'DevOps Learning Log'),
                   ('experience', 'Experience'), ('stats', 'GitHub Stats'), ('connect', "Let's Connect")):
    save(f'sections/{key}.svg', 48, [f'<rect x="0" y="10" width="5" height="28" rx="2" fill="{T}"/>', t(16, 32, title, 22, weight=700),
                                     f'<rect x="16" y="44" width="{W-16}" height="2" rx="1" fill="{BORDER}"/>'], title)

# about
rows = [('name', 'Deeksha Nayak'), ('location', 'Karnataka, India'), ('role', 'IT Infrastructure, Elogixa'), ('since', 'Nov 2024'),
        ('certified', 'AWS SAA · Aug 2026'), ('education', 'BCA 2024 · CGPA 9.16'), ('doing', ''), (None, 'Entra ID users and MFA'),
        (None, 'Microsoft 365 licences'), (None, 'Groups, access and devices'), ('building', 'AWS, Docker, Jenkins,'), ('', 'Kubernetes'),
        ('goal', 'AWS Cloud and DevOps')]
h = 70 + len(rows) * 28
p = [box(0, 0, W, h, BG), t(20, 34, '# deeksha.yaml', 14, DIM, 'mono')]
for i, (k, v) in enumerate(rows):
    y = 68 + i * 28
    if k is None:
        p.append(t(40, y, '- ' + v, 15, L, 'mono'))
    else:
        if k:
            p.append(t(20, y, k + ':', 15, S, 'mono'))
        p.append(t(132, y, v, 15, L, 'mono'))
save('about.svg', h, p, 'About Deeksha Nayak')

# stack: four tiles per row
src_groups = src[src.index('GROUPS = ['):src.index('TW, TH, GAP, LX')]
exec(src_groups)
p, y = [], 0
for gname, gc, items in GROUPS:
    p.append(t(0, y + 24, gname, 17, gc, weight=700))
    y += 36
    for i, (slug, name) in enumerate(items):
        x, yy = (i % 4) * 107, y + (i // 4) * 100
        p += [box(x, yy, 99, 92), icon(slug, x + 34, yy + 18, 32), t(x + 49.5, yy + 76, name, 12.5, weight=600, anchor='middle')]
    y += ((len(items) + 3) // 4) * 100 + 8
p.append(t(W, y + 10, '* familiarity', 12, DIM, 'mono', anchor='end'))
save('stack.svg', y + 20, p, 'Tech stack')


# project cards: pipeline as a two-column grid
def project(name, title, sub, desc, nodes, c):
    p, y = [], 36
    for ln in wrap(title, 30):
        p.append(t(20, y, ln, 21, weight=700)); y += 27
    p.append(t(20, y, sub, 13, c, 'mono')); y += 30
    for ln in wrap(desc, 46):
        p.append(t(20, y, ln, 15)); y += 23
    y += 8
    for i, (slug, lab) in enumerate(nodes):
        x, yy = 20 + (i % 2) * 196, y + (i // 2) * 58
        p += [box(x, yy, 184, 48, BG, 11), icon(slug, x + 14, yy + 13, 22), t(x + 46, yy + 29, f'{i+1}. {lab}', 14, weight=600)]
    h = y + ((len(nodes) + 1) // 2) * 58 + 10
    save(f'cards/{name}.svg', h, [box(0, 0, W, h, r=16)] + p, title)


project('three-tier', 'AWS Three-Tier Web Application', 'Multiple Availability Zones',
        'Designed and deployed a highly available three-tier application on AWS. Configured the VPC, subnets, load balancer, Auto Scaling, NGINX and database services.',
        [('amazonroute53', 'Route 53'), ('cloud', 'CloudFront'), ('awselasticloadbalancing', 'ALB'), ('cloud', 'Auto Scaling'), ('amazonec2', 'EC2'), ('nginx', 'NGINX'), ('mysql', 'MySQL')], T)
project('cicd', 'CI/CD Pipeline Automation', 'Django notes app',
        'Automated the CI/CD pipeline for an existing Django notes app using GitHub and Jenkins. Containerized it with Docker and deployed it using Kubernetes.',
        [('git', 'git push'), ('github', 'GitHub'), ('jenkins', 'Jenkins'), ('docker', 'Docker'), ('docker', 'Docker Hub'), ('kubernetes', 'Kubernetes')], S)

# experience
exec(src[src.index('EXP = ['):src.index('eh = 104')])
p, y = [], 0
for role, co, dates, desc, c in EXP:
    lines = wrap(desc, 46)
    h = 100 + len(lines) * 22
    p += [box(0, y, W, h), f'<rect x="0" y="{y+18}" width="4" height="40" rx="2" fill="{c}"/>', t(20, y + 32, role, 18, weight=700),
          t(20, y + 56, co, 14, c), t(20, y + 79, dates, 13, DIM, 'mono')]
    p += [t(20, y + 108 + i * 22, ln, 14.5, MUTED) for i, ln in enumerate(lines)]
    y += h + 14
save('experience.svg', y, p, 'Experience')

# call to action and footer
save('cta.svg', 150, [box(0, 0, W, 150), t(210, 46, 'Hiring for Cloud or DevOps?', 22, weight=700, anchor='middle'),
                      t(210, 78, 'AWS Certified Solutions Architect', 15, MUTED, anchor='middle'),
                      t(210, 101, '2 years in IT Infrastructure', 15, MUTED, anchor='middle'),
                      t(210, 130, '→ tap to email me', 15, L, 'mono', 600, 'middle')], 'Email me')
save('footer.svg', 110, [box(0, 0, W, 110, BG), t(210, 46, 'Thanks for stopping by', 20, cls='mono', weight=700, anchor='middle'),
                         t(210, 76, '✓ deployment successful', 15, L, 'mono', 600, 'middle')], 'Thanks for stopping by')
