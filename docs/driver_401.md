def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)

import secrets
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
