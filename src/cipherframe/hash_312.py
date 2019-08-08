from cryptography.hazmat.primitives import hashes, padding
        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data[:-n]
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
        if len(key) != KEY_LEN:
tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}
