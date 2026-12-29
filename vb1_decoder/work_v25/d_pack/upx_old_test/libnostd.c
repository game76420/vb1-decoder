static const char s[]="dll nostd payload 0123456789 dll nostd payload";
int __declspec(dllexport) add(int a,int b){return a+b+s[0];}
const char* __declspec(dllexport) msg(void){return s;}
