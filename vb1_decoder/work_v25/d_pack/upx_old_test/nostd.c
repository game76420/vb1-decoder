void _start(void){ __asm__ volatile("ret"); }
static const char pad[4096] = "nostdlib payload string for compression testing 0123456789";
const char* getpad(void){ return pad; }
