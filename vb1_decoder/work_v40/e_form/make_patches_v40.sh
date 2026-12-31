#!/bin/bash
# v40E patch 產生：相對 work_v40/backup_v39_*.py，patch -p1 可套
set -e
cd "$(dirname "$0")"
mkdir -p verify_apply
cp ../backup_v39_decoder.py verify_apply/vb1_decoder.py
cp ../backup_v39_gui.py verify_apply/vb1_gui.py
diff -u --label a/vb1_decoder.py --label b/vb1_decoder.py \
  ../backup_v39_decoder.py pkg_after/vb1_decoder.py \
  > patch_decoder.diff || true
diff -u --label a/vb1_gui.py --label b/vb1_gui.py \
  ../backup_v39_gui.py pkg_after/vb1_gui.py \
  > patch_gui.diff || true
cd verify_apply
patch -p1 < ../patch_decoder.diff
patch -p1 < ../patch_gui.diff
cmp vb1_decoder.py ../pkg_after/vb1_decoder.py
cmp vb1_gui.py ../pkg_after/vb1_gui.py
echo "verify_apply OK"
cd ..
sha256sum patch_decoder.diff patch_gui.diff pkg_after/vb1_decoder.py pkg_after/vb1_gui.py
wc -c patch_decoder.diff patch_gui.diff
