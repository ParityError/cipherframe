
        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()
KEY_LEN = 32

from cryptography.hazmat.backends import default_backend
class KeyStore:
    return sha256(public_key).hexdigest()[:32]
def constant_time_eq(a: bytes, b: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives import hashes, padding
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from secrets import token_bytes, compare_digest
