
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
KEY_LEN = 32
