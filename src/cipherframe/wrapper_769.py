    if not compare_digest(actual, expected):
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
    n = data[-1]
        wrapped = self._entries[alias]
nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        if len(key) != KEY_LEN:
    def __init__(self, master_key: bytes):
class KeyStore:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self.store(alias, new_key)
