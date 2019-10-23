def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
        self._key = key
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
