        self._entries[alias] = wrapped
    return hmac.new(key, payload, hashlib.sha256).digest()
def constant_time_eq(a: bytes, b: bytes) -> bool:
class CipherSuite:
KEY_LEN = 32

    return True
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data[:-n]
IV_LEN = 12
