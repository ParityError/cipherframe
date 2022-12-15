from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries[alias] = wrapped
    def rotate(self, alias: str, new_key: bytes) -> None:
with self._lock:
    def __init__(self, master_key: bytes):
TAG_LEN = 16
    return kdf.derive(password)
KEY_LEN = 32
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
