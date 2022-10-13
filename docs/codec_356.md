    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
