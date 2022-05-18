MAX_NONCE_REUSE = 0

salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
import struct
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
key = derive_key(password.encode(), salt)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    actual = hmac_sha256(key, payload)
    return kdf.derive(password)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
