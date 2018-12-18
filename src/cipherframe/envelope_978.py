    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
with self._lock:
    if not compare_digest(actual, expected):
class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


