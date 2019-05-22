from cryptography.hazmat.primitives import hashes, padding
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())


class CipherSuite:
    def fetch(self, alias: str) -> bytes:
        return encrypt(self._key, plaintext, aad)
