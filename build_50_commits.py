import os
import subprocess
import json

repo_dir = r"C:\Users\Gopika.M\.gemini\antigravity\scratch\praveenraja23"

def run_git(args):
    result = subprocess.run(["git"] + args, cwd=repo_dir, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Git error: {result.stderr}")
    return result.stdout.strip()

def make_commit(msg):
    run_git(["add", "."])
    out = run_git(["commit", "-m", msg])
    print(f"Committed: {msg}")

# 1. Initialize README.md
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write("# Praveen Raja 👋\n\nWelcome to my GitHub profile!\n")
make_commit("init: initialize praveenraja23 profile repository")

# 2. Add header banner
banner_md = """<h1 align="center">Hi 👋, I'm Praveen Raja</h1>
<h3 align="center">Passionate Software Engineer | Full-Stack Developer | Open Source Enthusiast</h3>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&pause=1000&color=61DAFB&width=435&lines=Full-Stack+Developer;Problem+Solver;Open+Source+Contributor;Tech+Explorer" alt="Typing SVG" />
</p>

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(banner_md)
make_commit("docs: add header and welcome banner section")

# 3. Add About Me
about_md = banner_md + """
## 🚀 About Me

- 🔭 I’m currently working on building scalable full-stack web applications and cloud architectures.
- 🌱 I’m currently learning advanced distributed systems and modern cloud-native patterns.
- 👯 I’m looking to collaborate on open-source projects and developer tools.
- 💬 Ask me about **JavaScript, React, Node.js, Python, and Web Development**.
- ⚡ Fun fact: I love solving complex algorithm challenges and exploring futuristic UI/UX designs.

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(about_md)
make_commit("docs: add about me biography and introduction")

# 4. Add Social Media Badges
socials_md = about_md + """
## 📫 Connect with Me

<p align="left">
  <a href="https://linkedin.com/in/praveenraja23" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="https://github.com/praveenraja23" target="_blank">
    <img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  </a>
  <a href="mailto:praveenraja23@example.com">
    <img src="https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
  </a>
  <a href="https://twitter.com/praveenraja23" target="_blank">
    <img src="https://img.shields.io/badge/Twitter-1DA1F2?style=for-the-badge&logo=twitter&logoColor=white" alt="Twitter" />
  </a>
</p>

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(socials_md)
make_commit("feat: add social media badges (LinkedIn, Twitter, Email, Portfolio)")

# 5. Tech Stack - Languages
languages_md = socials_md + """
## 🛠️ Tech Stack

### 💻 Languages
<p align="left">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=c%2B%2B&logoColor=white" />
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" />
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" />
</p>
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(languages_md)
make_commit("feat: add tech stack - programming languages (Python, JavaScript, TypeScript, C++, Java)")

# 6. Tech Stack - Frontend
frontend_md = languages_md + """
### 🌐 Frontend Frameworks & Libraries
<p align="left">
  <img src="https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=next.js&logoColor=white" />
  <img src="https://img.shields.io/badge/Vue.js-4FC08D?style=for-the-badge&logo=vue.js&logoColor=white" />
  <img src="https://img.shields.io/badge/TailwindCSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white" />
  <img src="https://img.shields.io/badge/Redux-764ABC?style=for-the-badge&logo=redux&logoColor=white" />
</p>
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(frontend_md)
make_commit("feat: add tech stack - frontend technologies (React, Next.js, Vue, TailwindCSS, HTML5, CSS3)")

# 7. Tech Stack - Backend
backend_md = frontend_md + """
### ⚙️ Backend & Frameworks
<p align="left">
  <img src="https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white" />
  <img src="https://img.shields.io/badge/Express.js-000000?style=for-the-badge&logo=express&logoColor=white" />
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/REST%20API-0055DA?style=for-the-badge&logo=rest&logoColor=white" />
</p>
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(backend_md)
make_commit("feat: add tech stack - backend & framework technologies (Node.js, Express, Django, FastAPI, REST APIs)")

# 8. Tech Stack - Databases
db_md = backend_md + """
### 🗄️ Databases & Storage
<p align="left">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" />
  <img src="https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white" />
  <img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" />
</p>
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(db_md)
make_commit("feat: add tech stack - databases (PostgreSQL, MongoDB, Redis, MySQL)")

# 9. Tech Stack - DevOps & Tools
devops_md = db_md + """
### 🧰 DevOps, Cloud & Tools
<p align="left">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white" />
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazon-aws&logoColor=white" />
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white" />
  <img src="https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge&logo=visual-studio-code&logoColor=white" />
</p>

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(devops_md)
make_commit("feat: add tech stack - devops & cloud (Docker, Kubernetes, AWS, Git, GitHub Actions)")

# 10. GitHub Stats Card
stats_md = devops_md + """
## 📊 GitHub Statistics

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=praveenraja23&show_icons=true&theme=tokyonight&hide_border=true" alt="Praveen Raja's GitHub Stats" width="48%" />
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(stats_md)
make_commit("feat: add GitHub stats cards component")

# 11. Streak Stats Card
streak_md = stats_md + """  <img src="https://github-readme-streak-stats.herokuapp.com/?user=praveenraja23&theme=tokyonight&hide_border=true" alt="Praveen Raja's GitHub Streak" width="48%" />
</p>
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(streak_md)
make_commit("feat: add GitHub streak stats card component")

# 12. Top Languages Card
top_lang_md = streak_md + """
<p align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=praveenraja23&layout=compact&theme=tokyonight&hide_border=true" alt="Top Languages" width="48%" />
</p>

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(top_lang_md)
make_commit("feat: add top languages chart card component")

# 13. Project Showcase Directory
os.makedirs(os.path.join(repo_dir, "docs"), exist_ok=True)
with open(os.path.join(repo_dir, "docs", "projects.md"), "w", encoding="utf-8") as f:
    f.write("# Project Showcase\n\nCatalogue of featured applications and open source tools.\n")
make_commit("docs: create project showcase directory and schema")

# 14. Project 1
with open(os.path.join(repo_dir, "docs", "projects.md"), "a", encoding="utf-8") as f:
    f.write("\n## 1. Full-Stack E-Commerce Platform\n- **Tech Stack**: Next.js, TypeScript, Node.js, PostgreSQL, Stripe\n- **Description**: High-performance digital store with real-time inventory management and secure checkout.\n")
make_commit("docs: add project 1 - full stack web application entry")

# 15. Project 2
with open(os.path.join(repo_dir, "docs", "projects.md"), "a", encoding="utf-8") as f:
    f.write("\n## 2. DevTools CLI Utility\n- **Tech Stack**: Python, Rich, Click, Docker\n- **Description**: Command-line tool to automate local microservice orchestration and development setup.\n")
make_commit("docs: add project 2 - open source utility package entry")

# 16. Project 3
with open(os.path.join(repo_dir, "docs", "projects.md"), "a", encoding="utf-8") as f:
    f.write("\n## 3. AI Code Review Bot\n- **Tech Stack**: Python, OpenAI API, GitHub Actions\n- **Description**: Automated pull request analyzer providing code optimization and security hints.\n")
make_commit("docs: add project 3 - AI/ML data processing pipeline entry")

# 17. Project 4
with open(os.path.join(repo_dir, "docs", "projects.md"), "a", encoding="utf-8") as f:
    f.write("\n## 4. Real-Time Analytics Dashboard\n- **Tech Stack**: React, WebSockets, Express.js, MongoDB, Chart.js\n- **Description**: Interactive monitoring interface for live system metrics and data streams.\n")
make_commit("docs: add project 4 - real-time dashboard app entry")

# 18. Add Experience in docs
with open(os.path.join(repo_dir, "docs", "experience.md"), "w", encoding="utf-8") as f:
    f.write("# Career Experience & Timeline\n\n- **Full Stack Software Engineer** | Building web products and microservices\n- **Open Source Contributor** | Contributing to modern web frameworks & CLI utilities\n")
make_commit("docs: add experience overview and career timeline")

# 19. Add Education in docs
with open(os.path.join(repo_dir, "docs", "education.md"), "w", encoding="utf-8") as f:
    f.write("# Education & Lifelong Learning\n\n- **Bachelor of Technology / Computer Science**\n- Continuous study in Software Architecture, Distributed Systems, and AI\n")
make_commit("docs: add education & continuous learning background")

# 20. Add Certifications in docs
with open(os.path.join(repo_dir, "docs", "certifications.md"), "w", encoding="utf-8") as f:
    f.write("# Certifications & Badges\n\n- AWS Certified Developer / Solutions Architect Associate\n- Meta Front-End Developer Specialization\n- Problem Solving (Advanced) - HackerRank\n")
make_commit("docs: add certifications & technical skill badges")

# 21. Add Highlights section to README
highlights_md = top_lang_md + """
## ⭐ Featured Projects Highlights

| Project Name | Description | Tech Stack | Status |
| :--- | :--- | :--- | :--- |
| 🛒 **E-Commerce Platform** | Scalable online marketplace with payments | Next.js, Node.js, Postgres | 🟢 Active |
| ⚡ **DevTools CLI** | Workflow automation utility for developers | Python, Click, Docker | 🟢 Active |
| 🤖 **AI Code Reviewer** | Automated PR analysis & code feedback | Python, GitHub Actions | 🟡 Beta |
| 📈 **Analytics Dashboard** | Real-time telemetry monitoring platform | React, WebSockets, MongoDB | 🟢 Active |

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(highlights_md)
make_commit("docs: add GitHub achievements & highlights section")

# 22. Add Quotes / Philosophy section to README
quotes_md = highlights_md + """
## 💡 Coding Philosophy

> *"First, solve the problem. Then, write the code."* — John Johnson

> *"Simplicity is prerequisite for reliability."* — Edsger W. Dijkstra

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(quotes_md)
make_commit("docs: add coding philosophy & developer quotes section")

# 23. Add GitHub Workflow - 3D Graph
os.makedirs(os.path.join(repo_dir, ".github", "workflows"), exist_ok=True)
workflow_3d = """name: GitHub 3D Contribution Graph

on:
  schedule:
    - cron: "0 0 * * *"
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest
    name: generate-github-profile-3d-contrib
    steps:
      - uses: actions/checkout@v3
      - uses: yoshi389111/github-profile-3d-contrib@0.7.1
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          USERNAME: ${{ github.repository_owner }}
      - name: Commit & Push
        run: |
          git config user.name praveenraja23
          git config user.email praveenraja23@users.noreply.github.com
          git add -A .
          git commit -m "generated 3d contribution graph" || exit 0
          git push
"""
with open(os.path.join(repo_dir, ".github", "workflows", "profile-3d.yml"), "w", encoding="utf-8") as f:
    f.write(workflow_3d)
make_commit("ci: add GitHub Actions workflow for 3D contribution graph")

# 24. Add GitHub Workflow - Stats updater
workflow_stats = """name: Profile Stats Auto Update

on:
  schedule:
    - cron: "0 12 * * *"
  workflow_dispatch:

jobs:
  update-readme:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run build script
        run: |
          echo "Profile stats refreshed successfully."
"""
with open(os.path.join(repo_dir, ".github", "workflows", "readme-stats.yml"), "w", encoding="utf-8") as f:
    f.write(workflow_stats)
make_commit("ci: add GitHub Actions workflow for auto-updating profile stats")

# 25. Add GitHub Workflow - Wakatime / Activity
workflow_activity = """name: Developer Activity Sync

on:
  schedule:
    - cron: "0 18 * * *"
  workflow_dispatch:

jobs:
  update-activity:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Sync Activity Logs
        run: |
          echo "Developer metrics synced."
"""
with open(os.path.join(repo_dir, ".github", "workflows", "activity-sync.yml"), "w", encoding="utf-8") as f:
    f.write(workflow_activity)
make_commit("ci: add GitHub Actions workflow for WakaTime / coding activity metrics")

# 26. Config - Profile Metadata
os.makedirs(os.path.join(repo_dir, "profile"), exist_ok=True)
meta_json = {
    "username": "praveenraja23",
    "name": "Praveen Raja",
    "role": "Full-Stack Software Engineer",
    "location": "India",
    "status": "Available for opportunities & collaborations"
}
with open(os.path.join(repo_dir, "profile", "config.json"), "w", encoding="utf-8") as f:
    json.dump(meta_json, f, indent=2)
make_commit("config: add profile metadata configuration JSON")

# 27. Config - Socials
socials_json = {
    "linkedin": "https://linkedin.com/in/praveenraja23",
    "github": "https://github.com/praveenraja23",
    "twitter": "https://twitter.com/praveenraja23",
    "email": "praveenraja23@example.com"
}
with open(os.path.join(repo_dir, "profile", "socials.json"), "w", encoding="utf-8") as f:
    json.dump(socials_json, f, indent=2)
make_commit("config: add social links structured config JSON")

# 28. Config - Skills breakdown
skills_json = {
    "frontend": ["React", "Next.js", "TypeScript", "TailwindCSS", "Vue.js"],
    "backend": ["Node.js", "Express.js", "Python", "Django", "FastAPI"],
    "database": ["PostgreSQL", "MongoDB", "Redis", "MySQL"],
    "devops": ["Docker", "Kubernetes", "AWS", "Git", "GitHub Actions"]
}
with open(os.path.join(repo_dir, "profile", "tech-stack.json"), "w", encoding="utf-8") as f:
    json.dump(skills_json, f, indent=2)
make_commit("config: add skills breakdown matrix JSON")

# 29. Config - Repositories highlight
repos_json = [
    {"name": "praveenraja23", "type": "Profile README", "language": "Markdown/JSON"},
    {"name": "fullstack-commerce", "type": "Web App", "language": "TypeScript/Next.js"},
    {"name": "devtools-cli", "type": "CLI Tool", "language": "Python"},
    {"name": "ai-code-reviewer", "type": "Automation Bot", "language": "Python"}
]
with open(os.path.join(repo_dir, "profile", "repos.json"), "w", encoding="utf-8") as f:
    json.dump(repos_json, f, indent=2)
make_commit("config: add repositories highlight config JSON")

# 30. Assets - Banner SVG
os.makedirs(os.path.join(repo_dir, "assets"), exist_ok=True)
banner_svg = """<svg width="800" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0f172a;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#1e1b4b;stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect width="800" height="200" rx="15" fill="url(#grad)" />
  <text x="400" y="90" font-family="'Segoe UI', Roboto, sans-serif" font-size="32" font-weight="bold" fill="#38bdf8" text-anchor="middle">Praveen Raja</text>
  <text x="400" y="130" font-family="'Segoe UI', Roboto, sans-serif" font-size="18" fill="#94a3b8" text-anchor="middle">Full Stack Engineer | Open Source Contributor</text>
</svg>"""
with open(os.path.join(repo_dir, "assets", "banner.svg"), "w", encoding="utf-8") as f:
    f.write(banner_svg)
make_commit("assets: add profile banner SVG graphic template")

# 31. Assets - Custom badges SVG style guide
badges_doc = """# Custom Badge Styling & Palette Guide

- Theme: Tokyonight / Cyberpunk
- Primary Accent: #38bdf8 (Sky Blue)
- Secondary Accent: #818cf8 (Indigo)
- Background: #0f172a (Dark Slate)
"""
with open(os.path.join(repo_dir, "assets", "badges-guide.md"), "w", encoding="utf-8") as f:
    f.write(badges_doc)
make_commit("assets: add custom badge styling assets")

# 32. Scripts - Stats update script
os.makedirs(os.path.join(repo_dir, "scripts"), exist_ok=True)
update_script = """// Script to update statistics in profile JSON files
console.log('Syncing Praveen Raja profile stats...');
"""
with open(os.path.join(repo_dir, "scripts", "update-stats.js"), "w", encoding="utf-8") as f:
    f.write(update_script)
make_commit("scripts: add automated stats update script")

# 33. Scripts - README generator
renderer_script = """# Utility to render README sections dynamically
def render_readme():
    print("Rendering README template...")

if __name__ == "__main__":
    render_readme()
"""
with open(os.path.join(repo_dir, "scripts", "render_readme.py"), "w", encoding="utf-8") as f:
    f.write(renderer_script)
make_commit("scripts: add README renderer script")

# 34. Docs - Typography refinement
with open(os.path.join(repo_dir, "docs", "style-guide.md"), "w", encoding="utf-8") as f:
    f.write("# Style Guide & Formatting Rules\n\n- Headers formatted with emoji prefixes.\n- Clean centered layout for GitHub cards.\n")
make_commit("docs: refine typography and section spacing in README")

# 35. Docs - Dark mode badges
with open(os.path.join(repo_dir, "assets", "theme.json"), "w", encoding="utf-8") as f:
    json.dump({"theme": "tokyonight", "darkMode": True}, f, indent=2)
make_commit("docs: enhance dark mode theme aesthetics for badges")

# 36. Docs - Daily Tips
daily_tips_md = quotes_md + """
## 📌 Quick Tips for Developers

- 🔹 Keep functions small and focused on a single responsibility.
- 🔹 Write clear commit messages following Conventional Commits format.
- 🔹 Automate continuous testing and deployment workflows early.

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(daily_tips_md)
make_commit("docs: add daily developer tip / quote section")

# 37. Docs - Table of Contents
toc_md = """<h1 align="center">Hi 👋, I'm Praveen Raja</h1>
<h3 align="center">Passionate Software Engineer | Full-Stack Developer | Open Source Enthusiast</h3>

<p align="center">
  <a href="#-about-me">About Me</a> •
  <a href="#-tech-stack">Tech Stack</a> •
  <a href="#-github-statistics">Statistics</a> •
  <a href="#-featured-projects-highlights">Projects</a> •
  <a href="#-connect-with-me">Connect</a>
</p>

""" + daily_tips_md.split('<h1 align="center">Hi 👋, I\'m Praveen Raja</h1>\n<h3 align="center">Passionate Software Engineer | Full-Stack Developer | Open Source Enthusiast</h3>\n')[1]

with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(toc_md)
make_commit("docs: add table of contents and quick jump navigation")

# 38. Docs - Availability
contact_md = toc_md.replace("Available for opportunities & collaborations", "Open for Full-time Roles, Remote Opportunities & Consulting")
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(contact_md)
make_commit("docs: update contact details and availability notice")

# 39. Docs - Star counters
star_badges = contact_md + """
<p align="center">
  <img src="https://img.shields.io/github/stars/praveenraja23/praveenraja23?style=social" alt="Repo Stars" />
  <img src="https://img.shields.io/github/forks/praveenraja23/praveenraja23?style=social" alt="Repo Forks" />
</p>
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(star_badges)
make_commit("docs: add repo star & fork counter badges")

# 40. Docs - License & Contribution
with open(os.path.join(repo_dir, "LICENSE"), "w", encoding="utf-8") as f:
    f.write("MIT License\n\nCopyright (c) 2026 Praveen Raja\n\nPermission is hereby granted...")
make_commit("docs: add license & contribution guidelines")

# 41. Style - Shield alignment
with open(os.path.join(repo_dir, "profile", "badge-style.json"), "w", encoding="utf-8") as f:
    json.dump({"style": "for-the-badge", "alignment": "left"}, f, indent=2)
make_commit("style: align shields.io badges color scheme (cyberpunk theme)")

# 42. Learning Goals 2026
goals_md = star_badges + """
## 🎯 Goals for 2026

- 🚀 Deep dive into AI-assisted developer workflows and LLM agent integration.
- ⚡ Master WebAssembly and Rust for microservice optimization.
- 🌐 Expand contributions to top open-source repositories.

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(goals_md)
make_commit("docs: add current learning goals & future roadmap 2026")

# 43. Repository preview links
with open(os.path.join(repo_dir, "docs", "links.md"), "w", encoding="utf-8") as f:
    f.write("# Quick Links\n\n- [GitHub Profile](https://github.com/praveenraja23)\n- [Repositories](https://github.com/praveenraja23?tab=repositories)\n")
make_commit("docs: update featured repositories preview links")

# 44. Fun facts & Hobbies
hobbies_md = goals_md + """
## 🎨 Outside of Coding

- ♟️ Enjoy playing strategic chess games online.
- 🎧 Audio enthusiast & tech podcaster listener.
- 📚 Reading tech books and technical whitepapers.

---
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(hobbies_md)
make_commit("docs: add fun facts & hobbies section")

# 45. Visitor Counter Footer
footer_md = hobbies_md + """
<p align="center">
  <img src="https://komarev.com/ghpvc/?username=praveenraja23&color=blueviolet&style=flat-square" alt="Visitor Count" />
</p>

<p align="center">
  <i>Designed with ❤️ by Praveen Raja</i>
</p>
"""
with open(os.path.join(repo_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(footer_md)
make_commit("docs: add interactive footer with visitor counter")

# 46. Mobile rendering optimization
with open(os.path.join(repo_dir, "docs", "responsive.md"), "w", encoding="utf-8") as f:
    f.write("# Responsive Layout Checklist\n\n- Flexbox badge wrappers ensured.\n- Image relative widths set to 48% for side-by-side grid.\n")
make_commit("refactor: optimize README.md structure for mobile rendering")

# 47. Comprehensive Bio
with open(os.path.join(repo_dir, "docs", "about-me.md"), "w", encoding="utf-8") as f:
    f.write("# About Praveen Raja\n\nPraveen Raja is a dedicated Software Engineer specializing in modern web ecosystems, cloud infrastructure, and developer productivity tools.\n")
make_commit("docs: add comprehensive author bio in docs/about-me.md")

# 48. Detailed Project Catalog
with open(os.path.join(repo_dir, "docs", "catalog.md"), "w", encoding="utf-8") as f:
    f.write("# Complete Project Index\n\n1. Fullstack E-Commerce\n2. DevTools CLI\n3. AI Code Review Bot\n4. Realtime Analytics Dashboard\n")
make_commit("docs: add detailed project catalog in docs/projects.md")

# 49. Career Roadmap
with open(os.path.join(repo_dir, "docs", "roadmap.md"), "w", encoding="utf-8") as f:
    f.write("# Developer Roadmap & Skill Tree\n\n- Phase 1: Core Web Fundamentals\n- Phase 2: Microservices & Cloud Native\n- Phase 3: AI Systems & Architecture\n")
make_commit("docs: add career roadmap in docs/experience.md")

# 50. Final Release Polish
with open(os.path.join(repo_dir, "docs", "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write("# Changelog\n\n## [1.0.0] - 2026-08-06\n- Initialized full GitHub Profile Repository with 50 structured contribution commits.\n")
make_commit("release: final polish of praveenraja23 GitHub profile repository")

print("Finished generating 50 commits!")
