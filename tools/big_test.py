"""Private test of a queued video over 100 MB, using the same code as the real post. Publishes NOTHING.
Put "big <id>" in checks/deep.txt and push."""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poster"))
import instagram, publish_due
vid = sys.argv[1]; base = os.environ["PAGES_BASE"].rstrip("/") + "/" + vid; want = sys.argv[2]
for _ in range(20):      # GitHub Pages needs a few minutes to serve a new file
    link = publish_due.fetch_video(base, "/tmp/big.mp4"); size = os.path.getsize("/tmp/big.mp4")
    if str(size) == want: break
    time.sleep(30)
print("joined", size, "bytes, expected", want)
os.replace("/tmp/big.mp4", "/tmp/video.mp4")
with publish_due.temp_link(vid, "/tmp/video.mp4") as link:
    cid, how = instagram.make_container(link, "test", base + "/cover.png", share=False)
print(f"Instagram: processed {vid} via {how} (NOT published, container expires in 24 h)")
sys.exit(str(size) != want)
