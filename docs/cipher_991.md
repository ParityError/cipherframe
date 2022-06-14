from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

IV_LEN = 12
MAX_NONCE_REUSE = 0

from hashlib import sha256, sha512, blake2b
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}

