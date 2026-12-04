"""Write one coloured pull-request icon per PR, like GitHub's own status icons."""
import json, os, pathlib, urllib.request

PRS = [
    "flashinfer-ai/flashinfer/9697",
    "flashinfer-ai/flashinfer/10174",
    "NVIDIA/cutlass/3964",
    "NVIDIA/cutlass/3974",
    "RIKEN-RCCS/accelerator_for_ozIMMU/2",
]

# GitHub octicons (16px): open/closed pull request, merge.
OPEN = "M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 3.427a.25.25 0 0 1 0-.354ZM3.75 2.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm0 9.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm8.25.75a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Z"
MERGED = "M5.45 5.154A4.25 4.25 0 0 0 9.25 7.5h1.378a2.251 2.251 0 1 1 0 1.5H9.25A5.734 5.734 0 0 1 5 7.123v3.505a2.25 2.25 0 1 1-1.5 0V5.372a2.25 2.25 0 1 1 1.95-.218ZM4.25 13.5a.75.75 0 1 0 0-1.5.75.75 0 0 0 0 1.5Zm8.5-4.5a.75.75 0 1 0 0-1.5.75.75 0 0 0 0 1.5ZM5 3.25a.75.75 0 1 0 0 .005V3.25Z"
CLOSED = "M3.25 1A2.25 2.25 0 0 1 4 5.372v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.251 2.251 0 0 1 3.25 1Zm9.5 5.5a.75.75 0 0 1 .75.75v3.378a2.251 2.251 0 1 1-1.5 0V7.25a.75.75 0 0 1 .75-.75Zm-2.03-5.273a.75.75 0 0 1 1.06 0l.97.97.97-.97a.748.748 0 0 1 1.265.332.75.75 0 0 1-.205.729l-.97.97.97.97a.751.751 0 0 1-.018 1.042.751.751 0 0 1-1.042.018l-.97-.97-.97.97a.749.749 0 0 1-1.275-.326.749.749 0 0 1 .215-.734l.97-.97-.97-.97a.75.75 0 0 1 0-1.06ZM2.5 12.75a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Zm0-9.5a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Zm10.25 8.75a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Z"
STYLE = {  # GitHub's colours
    "open": (OPEN, "#3fb950"),
    "draft": (OPEN, "#9198a1"),
    "merged": (MERGED, "#ab7df8"),
    "closed": (CLOSED, "#f85149"),
}

def state(pr):
    owner, repo, num = pr.split("/")
    req = urllib.request.Request(f"https://api.github.com/repos/{owner}/{repo}/pulls/{num}")
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    d = json.load(urllib.request.urlopen(req))
    if d.get("merged_at"):
        return "merged"
    if d["state"] == "closed":
        return "closed"
    return "draft" if d.get("draft") else "open"

out = pathlib.Path(os.environ.get("OUT", "out"))
out.mkdir(exist_ok=True)
for pr in PRS:
    s = state(pr)
    path, color = STYLE[s]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
           f'<title>{s}</title><path fill="{color}" d="{path}"/></svg>\n')
    (out / (pr.replace("/", "_") + ".svg")).write_text(svg)
    print(pr, s)
