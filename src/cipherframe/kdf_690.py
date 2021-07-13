    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}
