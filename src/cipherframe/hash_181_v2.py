
tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.backends import default_backend
IV_LEN = 12
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
    return True
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries[alias] = wrapped
    n = data[-1]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from secrets import token_bytes, compare_digest
    aesgcm = AESGCM(key)
