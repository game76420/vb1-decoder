#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 B 量化：v19 快取 vs v20 副本快取。
口徑：
- old：stats_v19 原口徑（clean drawn=visible!=False 且非 staging；
  重疊排除直接父子名；文字溢出單行/換行感知）
- new：clean drawn 再排除隱藏祖先子孫（GUI 修後行為）；
  重疊再排除祖孫對；其餘分類同 classify_overlap。
"""
import collections,json,os,pickle,sys
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(HERE,'../..'))
sys.path.insert(0,os.path.join(ROOT,'work_v17/audit'));sys.path.insert(0,os.path.join(ROOT,'work_v19'))
from audit_visual import text_width_px
from stats_v19 import wrap_lines,WRAP_CLASSES,stats as stats_v19

CONTAINER={'Frame','PictureBox','VBX:SSFrame','VBX:SSPanel','VBX:MhThreed','VBX:CGroupBox','VBX:VideoSoftElastic','VBX:ClfFld100','VBX:MhSpread','VBX:Label3D'}
DECOR={'Label','Shape','Line','Image','PictureBox','VBX:SSPanel','VBX:Label3D','VBX:MhThreed','VBX:SSFrame','Frame','VBX:PictureClip'}
INTERACT={'CommandButton','TextBox','ListBox','ComboBox','CheckBox','OptionButton','DriveListBox','DirListBox','FileListBox','HScrollBar','VScrollBar','VBX:SSCommand','VBX:SSCheck','VBX:SSOption','VBX:Grid','VBX:MhCardDeck','VBX:MMControl','VBX:Spin','VBX:SSRibbon','VBX:Mh3dButn','VBX:VideoSoftElastic','VBX:VideoSoftIndexTab','Data'}

def analyze(rows):
    c=collections.Counter();cat=collections.Counter();ev=collections.Counter()
    for r in rows:
        if r.get('error'): c['errors']+=1;continue
        for f in r['forms']:
            c['forms']+=1
            ctrls=f['controls'];byname={}
            for ctl in ctrls: byname.setdefault(ctl['name'],ctl)
            def chain(ctl):
                out=[];cur=ctl;seen=set()
                for _ in range(15):
                    pp=cur.get('parent_pos');pn=cur.get('parent_name');nxt=None
                    if pp is not None and 0<=pp<len(ctrls): nxt=ctrls[pp]
                    elif pn and pn in byname: nxt=byname[pn]
                    if nxt is None or id(nxt) in seen: break
                    seen.add(id(nxt));out.append(nxt);cur=nxt
                return out
            drawn_old=[];drawn_new=[]
            for ctl in ctrls:
                cls=ctl.get('class_name') or ''
                if cls.startswith('VBX:'):
                    app0=ctl.get('appearance') or {}
                    for fld in ('enabled','visible'):
                        ev[(cls,fld,(app0.get('confidence') or {}).get(fld),app0.get(fld))]+=1
                g=ctl.get('geometry')
                if not g or ctl.get('menu'): continue
                c['geom_controls']+=1
                app=ctl.get('appearance') or {}
                if app.get('visible') is False:
                    c['visible_false_hidden']+=1
                    if cls.startswith('VBX:'): c['vbx_visible_false_hidden']+=1
                    continue
                if ctl.get('outside_form_full'):
                    c['staging_hidden']+=1;continue
                drawn_old.append(ctl)
                anc=chain(ctl)
                ctl['_anc_ids']={id(a) for a in anc}
                if any((a.get('appearance') or {}).get('visible') is False for a in anc):
                    c['hidden_ancestor_hidden']+=1
                else:
                    drawn_new.append(ctl)
            c['clean_drawn_old']+=len(drawn_old);c['clean_drawn_new']+=len(drawn_new)
            for label,drawn in (('old',drawn_old),('new',drawn_new)):
                for ctl in drawn:
                    cap=(ctl.get('caption') or '').replace('&','')
                    if not cap: continue
                    c[f'text_shown_{label}']+=1
                    ag=ctl.get('geometry_abs') or ctl['geometry']
                    app=ctl.get('appearance') or {};fd=app.get('font')
                    size=fd['size'] if fd else 8.25;px=size*20/15.0
                    bold=bool(fd and fd.get('bold'))
                    wpx=text_width_px(cap,px,bold);width_px=ag[2]/15.0;height_px=ag[3]/15.0
                    if wpx>width_px: c[f'text_overflow_v17_{label}']+=1
                    cls=ctl.get('class_name') or ''
                    eff_w=max(width_px-px,1) if cls in ('CheckBox','OptionButton','VBX:SSCheck','VBX:SSOption') else width_px
                    if cls in WRAP_CLASSES:
                        lines=wrap_lines(cap,px,bold,eff_w)
                        if lines*px*1.25>height_px+px*0.3: c[f'text_overflow_wrap_{label}']+=1
                    elif wpx>eff_w: c[f'text_overflow_wrap_{label}']+=1
                for i in range(len(drawn)):
                    a=drawn[i];ga=a.get('geometry_abs') or a['geometry']
                    for b in drawn[i+1:]:
                        gb=b.get('geometry_abs') or b['geometry']
                        ix=max(0,min(ga[0]+ga[2],gb[0]+gb[2])-max(ga[0],gb[0]))
                        iy=max(0,min(ga[1]+ga[3],gb[1]+gb[3])-max(ga[1],gb[1]))
                        if ga[2]*ga[3]<=0 or gb[2]*gb[3]<=0: continue
                        ia=ix*iy
                        if ia<=0.5*min(ga[2]*ga[3],gb[2]*gb[3]): continue
                        if a.get('parent_name')==b['name'] or b.get('parent_name')==a['name']:
                            c[f'overlap_parent_child_{label}']+=1;continue
                        c[f'overlap_nonparent_{label}']+=1
                        if label!='new': continue
                        # classification on new drawn, ancestor excluded separately
                        if id(b) in a.get('_anc_ids',set()) or id(a) in b.get('_anc_ids',set()):
                            cat['A_ancestor_descendant']+=1;continue
                        ca,cb=a.get('class_name') or '?',b.get('class_name') or '?'
                        iou=ia/(ga[2]*ga[3]+gb[2]*gb[3]-ia)
                        contain_a=ia/(gb[2]*gb[3]);contain_b=ia/(ga[2]*ga[3])
                        if (contain_a>0.95 and ca in CONTAINER) or (contain_b>0.95 and cb in CONTAINER):
                            cat['B_container_contains']+=1
                        elif iou>0.85: cat['C_same_rect_stacked']+=1
                        elif (contain_a>0.95 or contain_b>0.95) and (ca in DECOR or cb in DECOR):
                            cat['E1_decor_contains']+=1
                        elif ca in DECOR or cb in DECOR: cat['E2_decor_overlap']+=1
                        elif ca in INTERACT and cb in INTERACT: cat['F_interactive_candidate']+=1
                        else: cat['G_other']+=1
    return dict(c),dict(cat),ev

if __name__=='__main__':
    out={}
    for label,path in (('v19',os.path.join(ROOT,'work_v19/controls_after.pkl')),('v20',os.path.join(HERE,'controls_v20.pkl'))):
        rows=pickle.load(open(path,'rb'))
        # cross-check old口徑 with stats_v19
        print(label,'stats_v19口徑',stats_v19(rows))
        c,cat,ev=analyze(rows)
        out[label]={'counter':c,'overlap_cat_new':cat}
        print(label,json.dumps(c,ensure_ascii=False,indent=1))
        print(label,'overlap_cat_new',cat,'sum',sum(cat.values()))
        # EV census for previously unmapped classes
        print(label,'EV census (unmapped-in-v19 classes):')
        classes=sorted({k[0] for k in ev})
        for cls in classes:
            line=[]
            for fld in ('enabled','visible'):
                d={str(k[2])+'/'+str(k[3]):v for k,v in ev.items() if k[0]==cls and k[1]==fld}
                line.append(f"{fld}={d}")
            print(' ',cls,' '.join(line))
    json.dump(out,open(os.path.join(HERE,'stats_v20.json'),'w'),ensure_ascii=False,indent=1)
