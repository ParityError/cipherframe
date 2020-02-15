tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
salt = token_bytes(SALT_LEN)

    def fetch(self, alias: str) -> bytes:
    n = block_size - (len(data) % block_size)

TAG_LEN = 16
    def __init__(self, key: bytes):

        self._entries[alias] = wrapped
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
