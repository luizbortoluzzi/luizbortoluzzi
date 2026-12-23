"""Generates assets/activity.svg from the public GitHub contribution calendar."""
import json
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
totalContributions weeks{firstDay contributionDays{contributionCount}}}}}}"""


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        body = json.load(res)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def render(calendar):
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in calendar["weeks"]]
    top = max(weeks + [1])
    step = 888 / max(len(weeks), 1)
    bars = "".join(
        f'<rect class="r" x="{56 + i * step:.1f}" y="{190 - max(2, n / top * 90):.1f}" width="5" '
        f'height="{max(2, n / top * 90):.1f}" rx="1" style="animation-delay:{i * .02:.2f}s"/>'
        for i, n in enumerate(weeks))
    total = f"{calendar['totalContributions']:,}"
    css = (ROOT / "assets/fonts.css").read_text()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 236" width="1000" height="236" role="img" aria-label="{total} contributions in the last year">
<style>{css}.r{{transform-origin:0 190px;animation:u .9s cubic-bezier(.2,.8,.2,1) both}}@keyframes u{{from{{transform:scaleY(0)}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="1000" height="236" fill="#0A0C0B"/>
<text x="56" y="62" font-size="24" class="s" fill="#8C9690"><tspan fill="#F2F5F3">{total}</tspan> contributions in the last year, week by week</text>
<g fill="#5BE584">{bars}</g><path d="M56 235H944" stroke="#222825" stroke-width="1.5"/></svg>'''


if __name__ == "__main__":
    calendar = fetch(os.environ["LOGIN"], os.environ["GITHUB_TOKEN"])
    (ROOT / "assets/activity.svg").write_text(render(calendar))
