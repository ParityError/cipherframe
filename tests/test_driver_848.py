def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
from secrets import token_bytes, compare_digest
import struct
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data[:-n]
