        wrapped = encrypt(self._master, key, alias.encode())
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class CipherSuite:
