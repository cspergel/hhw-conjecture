"""Turn the little-endian words into Lean-friendly printable base-64 digits."""
import gzip
from pathlib import Path
from struct import iter_unpack

here = Path(__file__).resolve().parent
raw = gzip.decompress((here.parent / 'hhw_927.bin.gz').read_bytes())
out = bytearray()
for (q,) in iter_unpack('<I', raw):
    if q >= 1 << 27:
        raise ValueError(q)
    out.extend((32+(q & 63), 32+((q >> 6) & 63), 32+((q >> 12) & 63),
                32+((q >> 18) & 63), 32+(q >> 24)))
(here / 'tree.ascii').write_bytes(out)
