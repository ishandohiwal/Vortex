# MOBILE ONLY GUIDE - No PC Needed
## Option A: Replit (EASIEST on mobile)
1. Install Replit app or open replit.com in Chrome -> Desktop Site ON
2. New Repl -> Import from GitHub -> paste your repo URL
3. Left panel -> Tools -> Secrets -> Add DISCORD_TOKEN = your token
4. Press Run - bot goes online! Keep tab open or use Replit Deployments for 24/7
## Option B: GitHub + Render (Mobile Browser)
1. Chrome -> 3 dots -> Desktop Site ON
2. github.com -> New repo -> Upload files from phone (Files app)
3. render.com -> New Web Service -> Connect repo -> Build pip install -r requirements.txt -> Start python main.py -> Env DISCORD_TOKEN
4. For FFmpeg music on Render: Add Build Command: apt-get update && apt-get install -y ffmpeg && pip install -r requirements.txt
## Option C: Pydroid / Termux (Advanced)
Install Pydroid 3, copy files, pip install, run main.py - phone must stay on.
