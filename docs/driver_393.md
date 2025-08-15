        return decrypt(self._key, blob, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped

    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
