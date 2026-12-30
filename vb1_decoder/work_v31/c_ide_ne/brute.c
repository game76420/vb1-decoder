#include <stdio.h>
#include <stdlib.h>
#include <string.h>
unsigned char *data; long dlen;
int imp[200],nimp;
int decode(unsigned char*stream,int n,int decl,unsigned char*out,int flagbits,int msb,int litbit,int posbits,int lenbias,int layout,int dm,int litinv,int ringinit,int ringpos,int*consumed){
  unsigned char ring[4096]; if(ringinit>=0) memset(ring,ringinit,4096);
  int rp=ringpos,p=0,olen=0;
  while(olen<decl&&p<n){
    int flags,nb;
    if(flagbits==8){flags=stream[p++];nb=8;}
    else{if(p+2>n)break;flags=stream[p]|(stream[p+1]<<8);p+=2;nb=16;}
    for(int i=0;i<nb;i++){
      if(olen>=decl||p>=n)break;
      int bit=msb?(flags>>(nb-1-i))&1:(flags>>i)&1;
      if(bit==litbit){
        int b=stream[p++]; if(litinv)b^=0xff;
        out[olen++]=b; if(ringinit>=0){ring[rp]=b;rp=(rp+1)&0xfff;}
      }else{
        if(p+2>n){*consumed=p;return olen;}
        int a=stream[p],b=stream[p+1];p+=2;int pos,ln;
        if(posbits==12){
          if(layout==0){pos=a|((b&0xf0)<<4);ln=(b&15)+lenbias;}
          else if(layout==1){pos=((a&0xf0)<<4)|b;ln=(a&15)+lenbias;}
          else if(layout==2){pos=a|((b&15)<<8);ln=(b>>4)+lenbias;}
          else{pos=((a&15)<<8)|b;ln=(a>>4)+lenbias;}
        }else if(posbits==11){
          if(layout==0){pos=a|((b&0xe0)<<3);ln=(b&31)+lenbias;}
          else if(layout==1){pos=((a&0xe0)<<3)|b;ln=(a&31)+lenbias;}
          else if(layout==2){pos=a|((b&7)<<8);ln=(b>>3)+lenbias;}
          else{pos=((a&7)<<8)|b;ln=(a>>3)+lenbias;}
        }else{
          if(layout==0){pos=a|((b&0xf8)<<5);ln=(b&7)+lenbias;}
          else if(layout==1){pos=((a&0xf8)<<5)|b;ln=(a&7)+lenbias;}
          else if(layout==2){pos=a|((b&31)<<8);ln=(b>>5)+lenbias;}
          else{pos=((a&31)<<8)|b;ln=(a>>5)+lenbias;}
        }
        if(dm==3){
          if(ringinit<0){*consumed=p;return olen;}
          for(int k=0;k<ln&&olen<decl;k++){int c=ring[(pos+k)&0xfff];out[olen++]=c;ring[rp]=c;rp=(rp+1)&0xfff;}
        }else{
          int dist=dm==0?pos+1:dm==1?pos:(1<<posbits)-pos;
          if(dist<=0||dist>olen+(ringinit>=0?4096:0)){*consumed=p;return olen;}
          for(int k=0;k<ln&&olen<decl;k++){int c=dist<=olen?out[olen-dist]:ring[(rp-dist)&0xfff];out[olen++]=c;if(ringinit>=0){ring[rp]=c;rp=(rp+1)&0xfff;}}
        }
      }
    }
  }
  *consumed=p;return olen;
}
int main(){
  FILE*f=fopen("samples/WINLITE.EXE","rb");fseek(f,0,SEEK_END);dlen=ftell(f);fseek(f,0,SEEK_SET);
  data=malloc(dlen);fread(data,1,dlen,f);fclose(f);
  unsigned char*seg2=data+1456;int seg2n=14837;
  unsigned char*seg3=data+16928;int seg3n=6128;
  for(int i=0;i<78;i++){unsigned char*b=data+1456+14839+i*8;if(b[1]==1)imp[nimp++]=b[2]|(b[3]<<8);}
  printf("import relocs %d\n",nimp);
  unsigned char*out=malloc(60000);
  typedef struct{double s;int olen,p,fb,msb,lit,pb,lb,lay,dm,inv,ri,rp,olen3,p3;double z3;}R;
  R best[30];memset(best,0,sizeof best);
  int rings[4][2]={{-1,0},{0x20,4078},{0,0},{0x20,0}};
  for(int fb=8;fb<=16;fb+=8)for(int msb=0;msb<2;msb++)for(int lit=0;lit<2;lit++)
  for(int pb=11;pb<=13;pb++)for(int lb_i=0;lb_i<3;lb_i++){int lb=(int[]){2,3,18}[lb_i];
  for(int lay=0;lay<4;lay++)for(int dm=0;dm<4;dm++)for(int inv=0;inv<2;inv++)
  for(int ri_i=0;ri_i<4;ri_i++){int ri=rings[ri_i][0],rp=rings[ri_i][1];
    if(dm==3&&ri<0)continue;
    int p;int olen=decode(seg2,seg2n,24128,out,fb,msb,lit,pb,lb,lay,dm,inv,ri,rp,&p);
    if(olen<8000)continue;
    int hits=0;for(int i=0;i<nimp;i++)if(imp[i]+1<olen&&out[imp[i]]==0xff&&out[imp[i]+1]==0xff)hits++;
    int zeros=0,print=0;for(int i=0;i<olen;i++){if(!out[i])zeros++;if(out[i]>=32&&out[i]<127)print++;}
    double s=hits*10.0+(double)zeros/olen*5+(olen>=24128?20:0)+(p>14000?10:0);
    if(s<30)continue;
    int p3;int olen3=decode(seg3,seg3n,52668,out,fb,msb,lit,pb,lb,lay,dm,inv,ri,rp,&p3);
    int z3=0;for(int i=0;i<olen3;i++)if(!out[i])z3++;
    R r={s,olen,p,fb,msb,lit,pb,lb,lay,dm,inv,ri,rp,olen3,p3,olen3?(double)z3/olen3:0};
    for(int i=0;i<30;i++)if(r.s>best[i].s){memmove(&best[i+1],&best[i],(29-i)*sizeof(R));best[i]=r;break;}
  }}
  for(int i=0;i<30;i++){R*r=&best[i];if(r->s<=0)break;
    printf("score=%.1f olen=%d p=%d fb=%d msb=%d lit=%d pb=%d lb=%d lay=%d dm=%d inv=%d ri=%d rp=%d | seg3 olen=%d p=%d zero=%.3f\n",
    r->s,r->olen,r->p,r->fb,r->msb,r->lit,r->pb,r->lb,r->lay,r->dm,r->inv,r->ri,r->rp,r->olen3,r->p3,r->z3);}
  return 0;
}
