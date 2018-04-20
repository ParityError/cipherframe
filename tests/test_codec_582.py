    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
tag = hmac_sha256(mac_key, ciphertext)

        if len(key) != KEY_LEN:
nonce = token_bytes(IV_LEN)
    return data[:-n]
    def fetch(self, alias: str) -> bytes:
        self._key = key
