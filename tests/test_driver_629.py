from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)
