import struct
def szdd_decompress(data):
    assert data[:4]==b"SZDD"
    exp=struct.unpack_from("<I",data,10)[0]
    payload=data[14:]
    ring=bytearray(b" "*4096); cur=0xFF0; out=bytearray(); i=0
    while i<len(payload) and len(out)<exp:
        flags=payload[i]; i+=1
        for bit in range(8):
            if i>=len(payload) or len(out)>=exp: break
            if (flags>>bit)&1:
                c=payload[i]; i+=1; out.append(c); ring[cur]=c; cur=(cur+1)&4095
            else:
                b0,b1=payload[i],payload[i+1]; i+=2
                pos=b0|((b1&0xf0)<<4); length=(b1&0xf)+3
                for k in range(length):
                    c=ring[(pos+k)&4095]; out.append(c); ring[cur]=c; cur=(cur+1)&4095
    return bytes(out[:exp])
