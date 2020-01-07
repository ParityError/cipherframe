    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
    return data[:-n]
        if len(key) != KEY_LEN:
