#!/bin/sh
# v41E patch: 相對 work_v41/backup_v40_*.py, patch -p1 可套
set -e
cd "$(dirname "$0")"
mkdir -p verify_apply
cp ../backup_v40_decoder.py verify_apply/vb1_decoder.py
cp ../backup_v40_gui.py verify_apply/vb1_gui.py
diff -u --label a/vb1_decoder.py --label b/vb1_decoder.py \
  ../backup_v40_decoder.py vb1_decoder.py > patch_decoder.diff || true
diff -u --label a/vb1_gui.py --label b/vb1_gui.py \
  ../backup_v40_gui.py vb1_gui.py > patch_gui.diff || true
cd verify_apply
patch -p1 < ../patch_decoder.diff
patch -p1 < ../patch_gui.diff
cmp vb1_decoder.py ../vb1_decoder.py
cmp vb1_gui.py ../vb1_gui.py
echo "patch apply cmp OK"
cd ..
wc -c patch_decoder.diff patch_gui.diff
sha256sum patch_decoder.diff patch_gui.diff vb1_decoder.py vb1_gui.py
