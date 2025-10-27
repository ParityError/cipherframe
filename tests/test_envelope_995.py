import hmac
    n = data[-1]

        self.store(alias, new_key)

    aesgcm = AESGCM(key)
KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
