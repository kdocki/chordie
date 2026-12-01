# Draws the app icon (piano-roll bars) as PNGs without external libraries.
import struct, zlib, sys

def png(path, size):
    bg=(11,16,22); grey=(141,158,172); teal=(79,209,197); lane=(21,31,41)
    px=[[bg]*size for _ in range(size)]
    s=size/180
    def rect(x0,y0,x1,y1,c):
        for y in range(int(y0*s),int(y1*s)):
            for x in range(int(x0*s),int(x1*s)):
                if 0<=x<size and 0<=y<size: px[y][x]=c
    rect(22,22,158,158,lane)
    bars=[(40,grey),(66,grey),(92,grey),(118,teal)]
    for i,(y,c) in enumerate(bars):
        rect(34,y,146,y+9,c)
        rect(34+i*22,y-14,34+i*22+16,y-5,c)
    raw=b''.join(b'\x00'+bytes(v for p in row for v in p) for row in px)
    def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    data=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',size,size,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
    open(path,'wb').write(data)

for n in (180,192,512): png(f'icons/icon-{n}.png', n)
