    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class CipherSuite:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
