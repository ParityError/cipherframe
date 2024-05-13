def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        if len(key) != KEY_LEN:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
from cryptography.hazmat.backends import default_backend
IV_LEN = 12
        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)
