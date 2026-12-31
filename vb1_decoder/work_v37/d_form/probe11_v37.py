#!/usr/bin/env python3
# v37 probe11: border 推定剩餘類別 + coord 推定類別 + picture icon
import collections, pickle
rows = pickle.load(open('../../work_v36/d_form/rows_after.pkl', 'rb'))
C = collections.Counter
BSC = ("Label", "TextBox", "PictureBox", "Image", "Shape", "Line",
       "VBX:Grid", "VBX:GRAPH", "VBX:MMControl", "VBX:ImageMan",
       "VBX:vsPrinter", "VBX:MDIChild", "VBX:Mh3dLabel", "VBX:MhInput",
       "VBX:SSDir", "VBX:SSFile", "VBX:MhFileList", "VBX:csPicture")
BEVEL = {"VBX:SSPanel": ("bevel_outer", "bevel_inner"),
         "VBX:SSCommand": ("bevel_width", "outline"),
         "VBX:SSRibbon": ("bevel_width", "outline"),
         "VBX:SSFrame": ("shadow_style",),
         "VBX:Label3D": ("border_state", "border_thickness"),
         "VBX:VideoSoftElastic": ("bevel_outer", "bevel_inner"),
         "VBX:SSMenu": ("bevel_topmenu", "bevel_dropdown")}
FIXED = {"CommandButton", "Frame", "ListBox", "ComboBox",
         "DriveListBox", "DirListBox", "FileListBox",
         "HScrollBar", "VScrollBar"}
bord = C(); coord = C(); icon = C()
for r in rows:
    for f in r['forms']:
        fapp = f.get('appearance') or {}
        for p in f.get('pictures') or []:
            if p.get('prop') == 0x23 and not p.get('sentinel'):
                icon[(fapp.get('control_box'),
                      (fapp.get('confidence') or {}).get('control_box'),
                      fapp.get('border_style'),
                      (fapp.get('confidence') or {}).get('border_style'),
                      p.get('width'), p.get('height'),
                      p.get('decode_ok'))] += 1
        for c in f['controls']:
            cls = c.get('class_name') or ''
            app = c.get('appearance') or {}
            conf = app.get('confidence') or {}
            if cls in ('Menu', 'Timer', 'VBX:CommonDialog', 'CheckBox',
                       'OptionButton', 'VBX:SSCheck', 'VBX:SSOption'):
                pass
            elif c.get('geometry'):
                bev_fields = BEVEL.get(cls, ())
                bev_proven = bool(bev_fields) and all(
                    conf.get(x) in ('證實', '預設證實') for x in bev_fields)
                band = (c.get('border_evidence') or {}).get('basis_band')
                if cls in BSC and conf.get('border_style') in ('證實', '預設證實'):
                    pass
                elif bev_proven:
                    pass
                elif cls in FIXED and app.get('fixed_chrome_proven'):
                    pass
                elif band in ('border_not_drawn_irrelevant',
                              'border_no_border_property_fixed_proven',
                              'border_cgroupbox_raised_shadow_stored_proven',
                              'border_bevel_colors_stored_proven'):
                    pass
                else:
                    bord[(cls, app.get('parse_ok'), band,
                          tuple(sorted((app.get('props') or {}).keys())))] += 1
            gev = c.get('geometry_evidence') or {}
            if c.get('geometry') and gev.get('confidence') == '推定':
                coord[(cls, app.get('parse_ok'), app.get('parse_error'))] += 1
print('== border inferred residual')
for k, v in bord.most_common(30):
    print(v, k)
print('== coord inferred')
for k, v in coord.most_common(30):
    print(v, k)
print('== form icon')
for k, v in icon.most_common(20):
    print(v, k)
