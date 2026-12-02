#!/bin/bash
# usage: shot.sh File.dc.html [height]
f=$1; h=${2:-0}; n=$(basename $f .dc.html)
node mk.js /home/claude/design/project/$f /home/claude/render/$n.html "${3:-{\}}" || exit 1
if [ "$h" = "0" ]; then
 google-chrome --headless=new --no-sandbox --disable-gpu --window-size=390,900 --virtual-time-budget=3000 --dump-dom file:///home/claude/render/$n.html 2>/dev/null | grep -o 'data-h="[0-9]*"'
else
 google-chrome --headless=new --no-sandbox --disable-gpu --window-size=390,$h --virtual-time-budget=3000 --screenshot=/home/claude/render/$n.png file:///home/claude/render/$n.html >/dev/null 2>&1; echo shot $n
fi
