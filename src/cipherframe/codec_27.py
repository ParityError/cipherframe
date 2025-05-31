    n = block_size - (len(data) % block_size)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_R = 8
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    return kdf.derive(password)
    return data + bytes([n]) * n
BLOCK_SIZE = 16
