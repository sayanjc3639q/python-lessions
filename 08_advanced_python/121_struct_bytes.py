# Topic: Binary Data with Struct and Bytearray

import struct
packed = struct.pack(">HH", 1024, 7)
unpacked = struct.unpack(">HH", packed)
print(packed, unpacked)

# Logic:
# struct packs and unpacks Python values to/from fixed-layout binary byte buffers.
