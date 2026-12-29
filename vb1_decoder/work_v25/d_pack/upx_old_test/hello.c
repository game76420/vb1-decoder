#include <stdio.h>
#include <string.h>
static const char msg[] = "VB decoder UPX roundtrip test payload 0123456789 abcdefghijklmnopqrstuvwxyz";
int main(int argc,char**argv){ printf("%s %d %zu\n", msg, argc, strlen(msg)); return 0; }
