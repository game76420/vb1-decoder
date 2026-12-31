#!/bin/sh
while ! grep -q TESTIDE_DONE queue_done.txt 2>/dev/null; do sleep 10; done
python3 -u tabindex_glvideo_v40.py > tabindex_glvideo_v40.log 2>&1
echo GLVIDEO_DONE >> queue_done.txt
