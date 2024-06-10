from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data + bytes([n]) * n

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise ValueError('invalid padding')
class KeyStore:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    def __init__(self, key: bytes):
TAG_LEN = 16
        raise ValueError('invalid padding')
