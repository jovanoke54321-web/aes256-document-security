import sys
from pathlib import Path

p = Path(sys.argv[1])
d = bytearray(p.read_bytes())
d[0] ^= 1
p.write_bytes(d)
print("1 bit diubah. Jalankan lagi untuk mengembalikan.")
