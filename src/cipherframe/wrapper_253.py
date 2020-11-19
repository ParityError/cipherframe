def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key
BLOCK_SIZE = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
