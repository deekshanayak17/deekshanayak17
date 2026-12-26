import sys
out = sys.argv[1]
def pic(path, alt, width=None, height=None, href=None):
    size = (f' width="{width}"' if width else '') + (f' height="{height}"' if height else '')
    base = 'https://raw.githubusercontent.com/deekshanayak17/deekshanayak17/main/assets'
    sources = ''
    # phone layouts exist for everything except badges and repo cards
    if not path.startswith(('badges/', 'cards/repo-')):
        sources += (f'<source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="{base}/light-mobile/{path}"/>'
                    f'<source media="(max-width: 600px)" srcset="{base}/dark-mobile/{path}"/>')
    sources += f'<source media="(prefers-color-scheme: light)" srcset="{base}/light/{path}"/>'
    t = f'<picture>{sources}<img src="{base}/dark/{path}"{size} alt="{alt}"/></picture>'
    return f'<a href="{href}">{t}</a>' if href else t
def ext(dark, light, alt, height):
    return (f'<picture><source media="(prefers-color-scheme: light)" srcset="{light}"/>'
            f'<img width="420" src="{dark}" alt="{alt}"/></picture>')
STREAK = 'https://streak-stats.demolab.com?user=deekshanayak17&hide_border=true&border_radius=16&'
streak_d = STREAK + 'background=161b22&ring=2dd4bf&fire=a3e635&currStreakNum=e6edf3&currStreakLabel=2dd4bf&sideNums=e6edf3&sideLabels=38bdf8&dates=8b949e&stroke=30363d'
streak_l = STREAK + 'background=f6f8fa&ring=0d9488&fire=4d7c0f&currStreakNum=1f2328&currStreakLabel=0d9488&sideNums=1f2328&sideLabels=0284c7&dates=59636e&stroke=d0d7de'
LANGS = 'https://github-readme-stats.vercel.app/api/top-langs/?username=deekshanayak17&layout=compact&hide_border=true&border_radius=16&langs_count=6&'
langs_d = LANGS + 'bg_color=161b22&title_color=2dd4bf&text_color=e6edf3'
langs_l = LANGS + 'bg_color=f6f8fa&title_color=0d9488&text_color=1f2328'
B = '<br/>'
md = f'''<div align="center">

{pic("header.svg", "Deeksha Nayak - AWS Cloud and DevOps", width="100%")}

{B}

{pic("badges/linkedin.svg", "LinkedIn", height=48, href="https://www.linkedin.com/in/deeksha-nayak-368243306")}
{pic("badges/email.svg", "Email", height=48, href="mailto:deekshanayak10@gmail.com")}

{B}{B}

{pic("sections/about.svg", "About Me", width="100%")}

{pic("about.svg", "deeksha.yaml: AWS Certified Solutions Architect, 2 years in IT Infrastructure, moving into Cloud and DevOps", width="100%")}

{B}{B}

{pic("sections/stack.svg", "Tech Stack", width="100%")}

{pic("stack.svg", "AWS EC2, EBS, S3, RDS, Auto Scaling, ELB, VPC, Route 53, CloudFront, IAM, CloudWatch, CloudTrail, Linux, Git, GitHub, Docker, Jenkins, Kubernetes, Entra ID, Microsoft 365, ManageEngine and ITSM (familiarity)", width="100%")}

{B}{B}

{pic("sections/projects.svg", "Featured Projects", width="100%")}

{pic("cards/three-tier.svg", "AWS Three-Tier Web Application", width="100%")}

{pic("cards/cicd.svg", "CI/CD Pipeline Automation", width="100%")}

{B}{B}

{pic("sections/learning.svg", "DevOps Learning Log", width="100%")}

{pic("cards/repo-linux.svg", "Linux (fork)", width="270", href="https://github.com/deekshanayak17/Linux")}
{pic("cards/repo-notes.svg", "django-notes-app-project (fork)", width="270", href="https://github.com/deekshanayak17/django-notes-app-project")}
{pic("cards/repo-k8s.svg", "kubernetes-v1.30.2-cluster-using-kubeadm (fork)", width="270", href="https://github.com/deekshanayak17/kubernetes-v1.30.2-cluster-using-kubeadm")}

{B}{B}

{pic("sections/experience.svg", "Experience", width="100%")}

{pic("experience.svg", "IT Infrastructure at Elogixa, AWS and DevOps Internship at MicroDegree, BCA", width="100%")}

{B}{B}

{pic("sections/stats.svg", "GitHub Stats", width="100%")}

{ext(streak_d, streak_l, "GitHub streak", 170)}
{ext(langs_d, langs_l, "Top languages", 170)}

{B}{B}

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/deekshanayak17/deekshanayak17/output/github-snake-dark.svg"/>
  <img width="100%" alt="Contribution snake" src="https://raw.githubusercontent.com/deekshanayak17/deekshanayak17/output/github-snake.svg"/>
</picture>

{B}{B}

{pic("sections/connect.svg", "Let's Connect", width="100%")}

{pic("cta.svg", "Hiring for Cloud or DevOps? Email me", width="100%", href="mailto:deekshanayak10@gmail.com")}

{B}

{pic("badges/email.svg", "Email", height=48, href="mailto:deekshanayak10@gmail.com")}
{pic("badges/linkedin.svg", "LinkedIn", height=48, href="https://www.linkedin.com/in/deeksha-nayak-368243306")}
{pic("badges/github.svg", "GitHub", height=48, href="https://github.com/deekshanayak17")}

{B}{B}

<img src="https://komarev.com/ghpvc/?username=deekshanayak17&label=profile+views&color=0d9488&style=flat-square" alt="Profile views"/>

{pic("footer.svg", "Thanks for stopping by", width="100%")}

</div>
'''
open(f'{out}/README.md', 'w').write(md)
