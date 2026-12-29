import os, re
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
data=open(exe,'rb').read()
for name in [b'BitBlt',b'gdi',b'GetPrivateProfileString',b'Kernel',b'sndPlaySound',b'MMSYSTEM']:
    print(name,[hex(m.start()) for m in re.finditer(re.escape(name),data)])
