
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


DEFAULT_SCRYPT_R = 8
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
