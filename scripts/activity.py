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
    step = 904 / max(len(weeks), 1)
    bars = "".join(
        f'<rect class="r" x="{48 + i * step:.1f}" y="{292 - max(3, n / top * 140):.1f}" width="{step - 5:.1f}" '
        f'height="{max(3, n / top * 140):.1f}" style="animation-delay:{i * .025:.2f}s"/>'
        for i, n in enumerate(weeks))
    total = f"{calendar['totalContributions']:,}"
    css = (ROOT / "assets/fonts.css").read_text()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 340" width="1000" height="340" role="img" aria-label="{total} contributions in the last year">
<style>{css}.r{{transform-origin:0 292px;animation:u .9s cubic-bezier(.2,.8,.2,1) both}}@keyframes u{{from{{transform:scaleY(0)}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="1000" height="340" fill="#000"/>
<rect x="5" y="5" width="990" height="330" fill="none" stroke="#39FF14" stroke-opacity=".28"/>
<path d="M5 27V5H27M973 5H995V27M995 313V335H973M27 335H5V313" fill="none" stroke="#39FF14" stroke-width="3"/>
<text x="44" y="54" font-size="22" class="m" fill="#22D3EE">[ LOG ] // CONTRIBUTIONS</text>
<text x="44" y="122" font-size="70" class="b" fill="#fff">{total}</text>
<text x="956" y="88" font-size="23" class="m" fill="#C9D1C9" text-anchor="end">in the last year,</text>
<text x="956" y="120" font-size="23" class="m" fill="#C9D1C9" text-anchor="end">one bar per week</text>
<g fill="#39FF14">{bars}</g></svg>'''


if __name__ == "__main__":
    calendar = fetch(os.environ["LOGIN"], os.environ["GITHUB_TOKEN"])
    (ROOT / "assets/activity.svg").write_text(render(calendar))
