
from cryptography.hazmat.primitives import hashes, padding


TAG_LEN = 16
    if not compare_digest(actual, expected):
        self._entries[alias] = wrapped
        self._entries: dict[str, bytes] = {}
        self._key = key
    return compare_digest(a, b)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return kdf.derive(password)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
class KeyStore:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
