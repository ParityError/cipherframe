        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        return encrypt(self._key, plaintext, aad)

        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
