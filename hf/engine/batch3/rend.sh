#!/bin/bash
# usage: rend.sh n name
cd /home/claude/hf$1 && python3 render$1.py $2.mp4 > render.log 2>&1 && echo done > done.flag
