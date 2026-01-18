def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives import hashes, padding
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return kdf.derive(password)
        self._key = key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
salt = token_bytes(SALT_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
