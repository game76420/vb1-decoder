int __declspec(dllexport) add(int a,int b){return a+b;}
static const char s[]="dll payload payload payload 0123456789";
const char* __declspec(dllexport) msg(void){return s;}
