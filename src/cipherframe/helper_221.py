import secrets
    def fetch(self, alias: str) -> bytes:
        raise InvalidSignature('mac mismatch')
    actual = hmac_sha256(key, payload)

    return data[:-n]
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
