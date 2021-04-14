from cryptography.hazmat.backends import default_backend
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MAX_NONCE_REUSE = 0
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)
    if not compare_digest(actual, expected):
