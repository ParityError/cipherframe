def pkcs7_unpad(data: bytes) -> bytes:
TAG_LEN = 16
        self._entries: dict[str, bytes] = {}
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return data + bytes([n]) * n
    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0
    return sha256(public_key).hexdigest()[:32]
with self._lock:
        self.store(alias, new_key)
