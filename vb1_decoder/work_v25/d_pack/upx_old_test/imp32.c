__declspec(dllimport) void __stdcall ExitProcess(unsigned);
__declspec(dllimport) void* __stdcall GetStdHandle(int);
__declspec(dllimport) int __stdcall WriteFile(void*,const void*,unsigned,unsigned*,void*);
static const char msg[]="import payload string 0123456789 abcdefghijklmnopqrstuvwxyz import payload";
static char big[8192]="bigdata bigdata bigdata 0123456789";
void start(void){unsigned n;WriteFile(GetStdHandle(-11),msg,sizeof(msg)-1,&n,0);ExitProcess(big[0]);}
