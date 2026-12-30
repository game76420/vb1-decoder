/* WinLite bit-LZSS / LZW 網格（v33-C 靜態分析工具，不執行樣本）。
   判準：消耗全部輸入位元（容許 <8 bit padding）且輸出長度
   恰等 declared；同時記錄長度誤差最小者與其消耗比例，
   避免「輸出先達上限即停」的假命中。 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned char *inbuf; static long inlen;
static unsigned char *outbuf; static long outcap;

typedef struct { long pos; unsigned acc; int nbits; long bytepos; int msb; } Bits;
static int getbits(Bits *b, int n) {
    while (b->nbits < n) {
        unsigned byte = b->bytepos < inlen ? inbuf[b->bytepos] : 0;
        b->bytepos++;
        if (b->msb) b->acc = (b->acc << 8) | byte;
        else b->acc |= byte << b->nbits;
        b->nbits += 8;
    }
    int v;
    if (b->msb) { b->nbits -= n; v = (b->acc >> b->nbits) & ((1u << n) - 1);
                  b->acc &= (1u << b->nbits) - 1; }
    else { v = b->acc & ((1u << n) - 1); b->acc >>= n; b->nbits -= n; }
    b->pos += n;
    return v;
}

/* 回輸出長度；-1 無效 offset；consumed 回填消耗位元 */
static long bit_lzss(long decl, int msb, int flag_lit, int obits,
                     int lbits, int minlen, int obias, int fill,
                     long *consumed) {
    Bits b = {0, 0, 0, 0, msb};
    long base = 0;
    if (fill >= 0) { base = 1L << obits; memset(outbuf, fill, base); }
    long out = base;
    long total = inlen * 8;
    while (b.pos < total && out - base <= decl * 4 + 4096) {
        if (getbits(&b, 1) == flag_lit) {
            outbuf[out++] = getbits(&b, 8);
        } else {
            long off = getbits(&b, obits) + obias;
            long ln = getbits(&b, lbits) + minlen;
            if (off == 0 || off > out) { *consumed = b.pos; return -1; }
            for (long i = 0; i < ln; i++) { outbuf[out] = outbuf[out - off]; out++; }
        }
    }
    *consumed = b.pos;
    return out - base;
}

int main(int argc, char **argv) {
    /* argv: streamfile decl */
    FILE *f = fopen(argv[1], "rb");
    fseek(f, 0, SEEK_END); inlen = ftell(f); fseek(f, 0, SEEK_SET);
    inbuf = malloc(inlen); fread(inbuf, 1, inlen, f); fclose(f);
    long decl = atol(argv[2]);
    outcap = decl * 4 + 200000;
    outbuf = malloc(outcap);
    long combos = 0, valid = 0, exact = 0;
    long best_err = 1L << 60; char best[256] = "";
    for (int msb = 0; msb < 2; msb++)
    for (int flag = 0; flag < 2; flag++)
    for (int obits = 10; obits <= 14; obits++)
    for (int lbits = 3; lbits <= 6; lbits++)
    for (int minlen = 2; minlen <= 3; minlen++)
    for (int obias = 0; obias < 2; obias++)
    for (int filli = 0; filli < 3; filli++) {
        int fill = filli == 0 ? -1 : filli == 1 ? 0 : ' ';
        long consumed; combos++;
        long out = bit_lzss(decl, msb, flag, obits, lbits, minlen,
                            obias, fill, &consumed);
        if (out < 0) continue;
        valid++;
        long remain = inlen * 8 - consumed;
        if (out == decl && remain >= 0 && remain < 8) {
            exact++;
            printf("EXACT msb=%d flag_lit=%d obits=%d lbits=%d minlen=%d obias=%d fill=%d remain=%ld\n",
                   msb, flag, obits, lbits, minlen, obias, fill, remain);
        }
        /* 只在近乎消耗全部輸入時比長度誤差 */
        if (remain >= 0 && remain < 64) {
            long err = labs(out - decl);
            if (err < best_err) {
                best_err = err;
                snprintf(best, sizeof best,
                    "msb=%d flag_lit=%d obits=%d lbits=%d minlen=%d obias=%d fill=%d out=%ld remain=%ld",
                    msb, flag, obits, lbits, minlen, obias, fill, out, remain);
            }
        }
    }
    printf("combos=%ld valid=%ld exact=%ld decl=%ld inlen=%ld\n",
           combos, valid, exact, decl, inlen);
    printf("best(full-consume) err=%ld %s\n", best_err, best);
    return 0;
}
