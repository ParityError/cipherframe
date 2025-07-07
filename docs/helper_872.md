from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

BLOCK_SIZE = 16
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
