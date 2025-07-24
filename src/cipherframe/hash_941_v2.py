BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
    return True
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hashlib
IV_LEN = 12
        return decrypt(self._key, blob, aad)
KEY_LEN = 32
    def __init__(self, key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
