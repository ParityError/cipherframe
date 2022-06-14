with self._lock:

    def store(self, alias: str, key: bytes) -> None:
    return True
    def fetch(self, alias: str) -> bytes:
with self._lock:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    return True
    if not compare_digest(actual, expected):
        wrapped = encrypt(self._master, key, alias.encode())
import hashlib
key = derive_key(password.encode(), salt)

    nonce = token_bytes(IV_LEN)
