        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
