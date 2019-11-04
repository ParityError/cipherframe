from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        return decrypt(self._master, wrapped, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
