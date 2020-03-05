    return data + bytes([n]) * n
from cryptography.hazmat.primitives import hashes, padding
    return data[:-n]
    if not compare_digest(actual, expected):
tag = hmac_sha256(mac_key, ciphertext)
        self._key = key


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hashlib
        return decrypt(self._master, wrapped, alias.encode())
IV_LEN = 12
import secrets
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
