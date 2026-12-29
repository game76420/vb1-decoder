import sys,struct,json
sys.path.insert(0,'.'); import vb1_decoder as D
p='../../work_v3/orig/vbrun100.dll'; data=open(p,'rb').read(); ne=D.NEFile(data); seg=ne.segments[106]; base=seg['file_off']
def s_at(rel):
 if not(0<rel<seg['length']): return None
 e=data.find(b'\0',base+rel)
 if e<0 or not(0<e-base-rel<=40): return None
 s=data[base+rel:e]; return s.decode() if all(32<=c<127 for c in s) else None
common=['CtlName','Index','hWnd','BackColor','ForeColor','Left','Top','Width','Height','Enabled','Visible','MousePointer','Caption','FontName','FontBold','FontItalic','FontStrikethru','FontUnderline','FontSize','TabIndex','Parent','DragMode','DragIcon','BorderStyle','TabStop','Tag','FormName','Text','BorderStyle']
CLASSES=['Form','PictureBox','Label','Frame','CommandButton','CheckBox','OptionButton','ComboBox','ListBox','TextBox','HScrollBar','VScrollBar','Timer','DriveListBox','DirListBox','FileListBox','Shape','Line','Image','Menu']
for cls in CLASSES:
 offs=[];i=0
 while True:
  i=data.find(cls.encode()+b'\0',i)
  if i<0:break
  if base<=i<base+seg['length']: offs.append(i-base)
  i+=1
 for noff in offs:
  for r in range(0,seg['length']-20,2):
   if struct.unpack_from('<H',data,base+r+6)[0]!=noff: continue
   arr=struct.unpack_from('<H',data,base+r+10)[0]
   if not(0<arr<seg['length']): continue
   entries=[];ok=True
   for j in range(80):
    w=struct.unpack_from('<h',data,base+arr+2*j)[0]
    if w==0:break
    if w<0:
     if -w>len(common): ok=False;break
     entries.append(common[-w-1])
    else:
     nm=s_at(struct.unpack_from('<H',data,base+w)[0]) if w<seg['length'] else None
     if not nm: ok=False;break
     entries.append(nm)
   if ok and len(entries)>=3:
    print(cls,'header',hex(r),'arr',hex(arr),entries)
