#!/usr/bin/env python3
# v32 D 合成測試: 文法整鏈/字型空白/z 自身不繪/子集 v32/排除例
import sys; sys.path.insert(0,'pkg_after'); import vb1_gui as g, vb1_decoder as d
PASS=FAIL=0
def check(name,cond):
 global PASS,FAIL
 if cond: PASS+=1; print('PASS',name)
 else: FAIL+=1; print('FAIL',name)
STREAMS=[
 ('VBX:SSDir','ff05535344697204011d011eff1fff20002100235301a0442412002601ff06d809d002f70864051602001c002aff2c00ff0dd11b00000000000000000000091c000000000000000000000000',[2520,720,2295,1380]),
 ('VBX:SSFile','ff06535346696c6504011f032000210022ff24ff25002600285301a0442912002b013803ff06f000d0027f0880071603001e0030ff320033ff35032a2e2a36ff37003b00ff0fe91c211d0000000000000000000000000000000000000000591d911d0000',[240,720,2175,1920]),
 ('VBX:SSDrive','ff07535344726976651b011cff1d001e5303a0401f12002101ff05d809e808b70c68011501001a0023080024ff25ff26ff27ff2900ff08411c0000000000000000000000000000',[2520,2280,3255,360]),
 ('VBX:SSMenu','ff0653534d656e75ff02182470081e001e000a000000000b010c010d010f00100111001200130114001701ff00',[9240,2160,30,30]),
 ('VBX:VBAScroll','ff095642415363726f6c6cff019a0b0000028007000005b004000006003c000007780000000a020b0d0700000c3c2300000d5d02000011cf120000121f0e0000ff00',None),
 ('VBX:Gauge','ff054761756765ff02ef014a01d101e8080cc0c0c0000dff0000000e05000f0500100500110500130a00150116ff18000000001923001a001b0100',[495,330,465,2280]),
 ('VBX:ClfFld100','ff09436c66466c64313030ff0280800000030000d0026f0967020700000921000a21000b0c000c0c000d00000000',[0,720,2415,615]),
 ('VBX:Init','ff04496e6974ff0248125802500150010a000b000c000d00ff00',[4680,600,336,336]),
 ('VBX:VBMailslots','ff0b56424d61696c736c6f7473ff01040b3c001e001e0005000006115c6d61696c736c6f745c67656e6572616c07a40108042009000a00000b00000c00000d0000ff00',[2820,60,30,30]),
]
STREAMS += [('ComboBox','071f02ff02c0c0c0000300000000040f000f00f6092c010b1220001d00ff00',[15,15,2550,300]),
 ('ComboBox','071f02ff02c0c0c0000300000000040f000f00f6092c010b1206001d00ff00',[15,15,2550,300])]
for cls,hexs,geom in STREAMS:
 s=bytes.fromhex(hexs)
 for mod in (g,d):
  p,ok,err=mod._fp_parse_props(s,cls)
  check(f'{cls} {mod.__name__} parse_ok',ok)
  if geom:
   anch=mod._fp_anchored_geometry(s,cls)
   check(f'{cls} {mod.__name__} anchored geom',anch and anch['vals']==geom and anch['parse_ok'])
# font whitespace / exclusion
def ctl(cls,**kw):
 c={'class_name':cls,'geometry':[0,0,1000,300],'geometry_abs':[0,0,1000,300],
    'appearance':{'visible':True,'confidence':{'visible':'預設證實'},'parse_ok':True},
    'caption':None,'caption_confidence':None,'caption_source':None,
    'text':None,'text_confidence':None,'parent_pos':None,'pictures':[]}
 c.update(kw); return c
cases=[
 ('Label ws proven',ctl('Label',caption=' ',caption_confidence='證實',caption_source='ff00-seq'),'font_no_glyphs_whitespace_proven'),
 ('Frame ws excluded',ctl('Frame',caption=' ',caption_confidence='證實',caption_source='ff00-seq'),'font_default_or_parsed_inferred'),
 ('Label ws inferred cap excluded',ctl('Label',caption=' ',caption_source='scan'),'font_default_or_parsed_inferred'),
 ('TextBox ws proven',ctl('TextBox',text='  ',text_confidence='證實'),'font_no_glyphs_whitespace_proven'),
 ('TextBox text excluded',ctl('TextBox',text=' x ',text_confidence='證實'),'font_default_or_parsed_inferred'),
 ('ClfFld no font prop',ctl('VBX:ClfFld100'),'font_no_font_property_fixed_proven'),
]
for name,c,band in cases:
 g._fp_font_evidence([c]); check(name,c['font_evidence']['basis_band']==band)
# z self nothing / shape symmetric / label ext
def app(**kw):
 a={'visible':True,'confidence':{'visible':'預設證實'},'parse_ok':True}; a.update(kw); return a
lab=ctl('Label',caption='',caption_confidence='證實',caption_source='ff00-seq',
        appearance=app(back_style=0,border_style=0,confidence={'visible':'預設證實','back_style':'證實','border_style':'證實'}))
btn=ctl('CommandButton',caption='OK',geometry=[100,100,1000,300],geometry_abs=[100,100,1000,300],appearance=app())
g._fp_zorder_evidence([lab,btn])
check('z self nothing Label',lab['zorder_evidence']['basis_band']=='overlap_nothing_self_z_irrelevant')
check('z other nothing still',btn['zorder_evidence']['basis_band'] in ('overlap_nothing_z_irrelevant','ancestor_descendant_z_proven'))
shp=ctl('Shape',geometry=[0,0,2000,2000],geometry_abs=[0,0,2000,2000],
        appearance=app(back_style=0,fill_style=1,border_width=1,confidence={'visible':'預設證實','back_style':'證實'}))
inner=ctl('CommandButton',caption='OK',geometry=[500,500,500,300],geometry_abs=[500,500,500,300],appearance=app())
g._fp_zorder_evidence([shp,inner])
check('z shape ctl symmetric v32',shp['zorder_evidence']['basis_band']=='overlap_painted_subset_disjoint_v32_z_irrelevant')
check('z shape other v30',inner['zorder_evidence']['basis_band']=='overlap_painted_subset_disjoint_z_irrelevant')
# solid shape excluded
shp2=ctl('Shape',geometry=[0,0,2000,2000],geometry_abs=[0,0,2000,2000],
        appearance=app(back_style=1,fill_style=0,border_width=1,confidence={'visible':'預設證實','back_style':'證實'}))
inner2=ctl('CommandButton',caption='OK',geometry=[500,500,500,300],geometry_abs=[500,500,500,300],appearance=app())
g._fp_zorder_evidence([shp2,inner2])
check('z solid shape excluded',shp2['zorder_evidence']['confidence']=='推定')
# transparent label 12pt band=360
tlab=ctl('Label',caption='Title',geometry=[0,0,2000,1000],geometry_abs=[0,0,2000,1000],
 appearance=app(back_style=0,border_style=0,word_wrap=False,font={'name':'MS Sans Serif','size':12.0,'flag':0},
  confidence={'visible':'預設證實','back_style':'證實','border_style':'證實','font':'證實','word_wrap':'預設證實'}))
below=ctl('CommandButton',caption='OK',geometry=[0,400,1000,300],geometry_abs=[0,400,1000,300],appearance=app())
g._fp_zorder_evidence([tlab,below])
check('z transp label 12pt below band',below['zorder_evidence']['basis_band']=='overlap_painted_subset_disjoint_v32_z_irrelevant')
tlab2=ctl('Label',caption='Title',geometry=[0,0,2000,1000],geometry_abs=[0,0,2000,1000],
 appearance=app(back_style=0,border_style=0,word_wrap=True,font={'name':'MS Sans Serif','size':12.0,'flag':0},
  confidence={'visible':'預設證實','back_style':'證實','border_style':'證實','font':'證實','word_wrap':'證實'}))
below2=ctl('CommandButton',caption='OK',geometry=[0,400,1000,300],geometry_abs=[0,400,1000,300],appearance=app())
g._fp_zorder_evidence([tlab2,below2])
check('z transp label wordwrap excluded',below2['zorder_evidence']['confidence']=='推定')
print(f'SYNTHETIC {PASS} PASS / {FAIL} FAIL')
sys.exit(1 if FAIL else 0)
