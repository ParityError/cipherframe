    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n

    return kdf.derive(password)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
