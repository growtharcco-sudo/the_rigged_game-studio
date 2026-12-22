"""The `media` branch holds only the videos waiting to be posted, served by GitHub Pages.

It is rebuilt as a single fresh commit every time, so its history never grows.
  python poster/media_branch.py add <id> <video.mp4> <cover.png>   # queue a video
  python poster/media_branch.py prune                               # drop everything already posted
"""
import os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sh(*a, cwd=None, check=True):
    return subprocess.run(a, cwd=cwd, check=check, text=True, capture_output=True)


def _url():
    """In GitHub Actions use the job's token; locally (or in Claude's workspace) git's own credentials apply."""
    url = sh("git", "remote", "get-url", "origin", cwd=ROOT).stdout.strip()
    tok, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    if tok and repo: url = f"https://x-access-token:{tok}@github.com/{repo}.git"
    return url


def _checkout():
    url = _url()
    tmp = tempfile.mkdtemp()
    r = sh("git", "clone", "--depth", "1", "--branch", "media", url, tmp, check=False)
    if r.returncode:                               # first run: no media branch yet
        shutil.rmtree(tmp); os.makedirs(tmp)
        sh("git", "init", "-q", cwd=tmp); sh("git", "remote", "add", "origin", url, cwd=tmp)
    return tmp


def _publish(tmp):
    open(os.path.join(tmp, ".nojekyll"), "w").close()
    site = os.path.join(ROOT, "pages")                      # home, privacy and terms pages always stay on the site
    for f in os.listdir(site) if os.path.isdir(site) else []:
        shutil.copy(os.path.join(site, f), os.path.join(tmp, f))
    shutil.rmtree(os.path.join(tmp, ".git"), ignore_errors=True)
    url = _url()
    sh("git", "init", "-q", "-b", "media", cwd=tmp)
    sh("git", "config", "user.name", "rg-bot", cwd=tmp); sh("git", "config", "user.email", "rg-bot@users.noreply.github.com", cwd=tmp)
    sh("git", "add", "-A", cwd=tmp); sh("git", "commit", "-q", "-m", "media queue", "--allow-empty", cwd=tmp)
    sh("git", "push", "-q", "-f", url, "media", cwd=tmp)


PART = 90 * 1024 * 1024      # GitHub refuses files over 100 MB, so bigger videos are stored in pieces and joined again when posting.


def _put(video, d):
    """Copy the video, or split it into video.mp4.p0, p1... with parts.json (size and sha256 of the whole file)."""
    import hashlib, json
    if os.path.getsize(video) <= PART: shutil.copy(video, os.path.join(d, "video.mp4")); return
    if os.path.exists(os.path.join(d, "video.mp4")): os.remove(os.path.join(d, "video.mp4"))
    h, n = hashlib.sha256(), 0
    with open(video, "rb") as f:
        while b := f.read(PART): open(os.path.join(d, f"video.mp4.p{n}"), "wb").write(b); h.update(b); n += 1
    json.dump({"parts": n, "size": os.path.getsize(video), "sha256": h.hexdigest()}, open(os.path.join(d, "parts.json"), "w"))


def _has(tmp, vid): return any(os.path.exists(os.path.join(tmp, vid, f)) for f in ("video.mp4", "parts.json"))


def add(vid, video, cover):
    """Add a video, then re-check it is really on the branch (another run may have pushed at the same moment)."""
    import time
    for attempt in range(4):
        tmp = _checkout()
        d = os.path.join(tmp, vid); os.makedirs(d, exist_ok=True)
        _put(video, d); shutil.copy(cover, os.path.join(d, "cover.png"))
        _publish(tmp)
        time.sleep(5)
        chk = _checkout()
        if _has(chk, vid): print("media branch has", vid); return
        print("video was overwritten by a parallel run, retrying"); time.sleep(10)
    raise SystemExit("could not add video to media branch")


def is_done(vid):
    """True only when a Reel is live on BOTH Instagram and YouTube (or Samrit skipped it). Only then may its video go."""
    import json
    p = os.path.join(ROOT, "posted", vid)
    if os.path.isdir(p + "__skipped"): return not os.path.exists(os.path.join(ROOT, "queue", vid, "post.json"))
    if os.path.exists(os.path.join(ROOT, "queue", vid, "post.json")): return False
    try: r = json.load(open(os.path.join(p, "result.json")))
    except (OSError, ValueError): return False
    return bool(r.get("ig_media_id") and r.get("yt_video_id"))


def prune():
    """Delete posted videos from cloud storage. Never touches Instagram or YouTube."""
    tmp = _checkout(); gone = [n for n in os.listdir(tmp) if os.path.isdir(os.path.join(tmp, n)) and not n.startswith((".", "_")) and is_done(n)]
    for n in gone: shutil.rmtree(os.path.join(tmp, n))
    if gone: _publish(tmp)
    shutil.rmtree(tmp, ignore_errors=True); print("cloud storage: deleted", ", ".join(gone) or "nothing, already clean")


def clean():
    """Delete leftover local renders of posted Reels (git-ignored files only). The brief, spec and links stay."""
    q = os.path.join(ROOT, "queue"); gone = []
    for n in os.listdir(q) if os.path.isdir(q) else []:
        if os.path.isdir(os.path.join(q, n)) and is_done(n): shutil.rmtree(os.path.join(q, n)); gone.append(n)
    print("local storage: deleted", ", ".join(gone) or "nothing, already clean")


if __name__ == "__main__":
    if sys.argv[1] == "add": add(*sys.argv[2:5])
    elif sys.argv[1] == "check": print("on media branch" if _has(_checkout(), sys.argv[2]) else "MISSING")
    elif sys.argv[1] == "prune": prune()
    elif sys.argv[1] == "clean": clean(); prune()
