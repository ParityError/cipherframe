from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def fetch(self, alias: str) -> bytes:
        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
