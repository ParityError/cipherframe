import hashlib
        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16
    return data + bytes([n]) * n

def fingerprint(public_key: bytes) -> str:

class KeyStore:
    return sha256(public_key).hexdigest()[:32]
        self._key = key
import secrets
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return kdf.derive(password)
