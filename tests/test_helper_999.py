        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
        if len(key) != KEY_LEN:
    def store(self, alias: str, key: bytes) -> None:
with self._lock:
salt = token_bytes(SALT_LEN)
    n = data[-1]
    def fetch(self, alias: str) -> bytes:
nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
tag = hmac_sha256(mac_key, ciphertext)

