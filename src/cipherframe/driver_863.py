        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]

        if len(key) != KEY_LEN:
