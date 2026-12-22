"""Which way does Instagram accept a video over 100 MB? Tries several, publishes NOTHING. checks/deep.txt: "big <id>" """
import os, subprocess, sys, time, requests
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poster"))
import instagram as I, publish_due
vid = sys.argv[1]; pages = os.environ["PAGES_BASE"].rstrip("/"); base = f"{pages}/{vid}"
publish_due.fetch_video(base, "/tmp/big.mp4")
subprocess.run("ffmpeg -v error -y -i /tmp/big.mp4 -c:v copy -c:a aac -b:a 128k -use_editlist 0 -movflags +faststart /tmp/clean.mp4", shell=True, check=True)
open("/tmp/small.mp4", "wb").write(requests.get(f"{pages}/_test/video.mp4", timeout=120).content)
def show(name, f):
    try: print(name, "->", f())
    except Exception as e: print(name, "-> FAILED", str(e)[:350])
show("A small file, direct upload", lambda: I.make_container(None, "test", None, local_path="/tmp/small.mp4", share=False)[1])
show("B big file, 128k audio, no edit list, direct upload", lambda: I.make_container(None, "test", None, local_path="/tmp/clean.mp4", share=False)[1])
repo = os.environ["GITHUB_REPOSITORY"]; tag = f"media-test-{int(time.time())}"
try:
    os.rename("/tmp/clean.mp4", "/tmp/video.mp4")
    subprocess.run(["gh", "release", "create", tag, "/tmp/video.mp4", "/tmp/big.mp4", "--repo", repo, "--prerelease", "--title", "temporary upload test", "--notes", "deleted automatically"], check=True)
    for n in ("video.mp4", "big.mp4"):
        show(f"C {'128k audio' if n[0]=='v' else 'original'} file by release link", lambda: I.make_container(f"https://github.com/{repo}/releases/download/{tag}/{n}", "test", None, share=False)[1])
finally: subprocess.run(["gh", "release", "delete", tag, "--repo", repo, "--yes", "--cleanup-tag"])
