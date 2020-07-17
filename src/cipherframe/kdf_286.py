        return decrypt(self._master, wrapped, alias.encode())
    return True

from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = self._entries[alias]
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:

    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)
BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
