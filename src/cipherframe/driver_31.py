    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
    n = data[-1]
import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    aesgcm = AESGCM(key)
    def fetch(self, alias: str) -> bytes:
    return sha256(public_key).hexdigest()[:32]

    return data[:-n]
