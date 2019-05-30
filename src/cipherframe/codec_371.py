class CipherSuite:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
    return True
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import struct
import hashlib
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def fetch(self, alias: str) -> bytes:
    return data[:-n]
    return kdf.derive(password)
import struct
    n = data[-1]
    n = block_size - (len(data) % block_size)
