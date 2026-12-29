for fn in ('vb1_decoder.py','vb1_gui.py'):
 src=open(fn,encoding='utf-8').read()
 src=src.replace('_fp_pt(["VBX:SSRibbon"], [18, 23], "i32")','_fp_pt(["VBX:SSRibbon"], [18, 23], "pic")')
 src=src.replace('_fp_pt(["VBX:Label3D"], [27, 28], "i32")','_fp_pt(["VBX:Label3D"], [27, 28], "pic")')
 old='''    "VBX:CommonDialog": [{5: "str", 8: "str", 35: "u8"}],
}'''
 new='''    "VBX:CommonDialog": [{5: "str", 8: "str", 35: "u8"}],
    # 第二十四輪 B：MODEL 圖片槽 pic variant（主表走不完才試，
    # 整鏈走完才採；Mh3dButn PictureTop/Left/Right/Bottom/
    # Focus/Pressed/Disabled、MhCommand PictureUp/Down、
    # Grid/GRAPH Picture、MhTool PictureUp/Down/Disabled）
    "VBX:Mh3dButn": [{k: "pic" for k in
                      (32, 33, 34, 35, 40, 41, 42, 50)}],
    "VBX:MhCommand": [{23: "pic", 24: "pic"}],
    "VBX:Grid": [{39: "pic", 41: "u8"}],
    "VBX:GRAPH": [{48: "pic"}],
    "VBX:MhTool": [{32: "pic", 33: "pic", 34: "pic"}],
}'''
 assert old in src,fn
 src=src.replace(old,new,1)
 open(fn,'w',encoding='utf-8').write(src)
print('ok')
