MAX_NONCE_REUSE = 0
    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
    return data + bytes([n]) * n
