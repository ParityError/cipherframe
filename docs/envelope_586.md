
    aesgcm = AESGCM(key)
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data + bytes([n]) * n
class KeyStore:
        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return True
        raise InvalidSignature('mac mismatch')
key = derive_key(password.encode(), salt)
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_P = 1

