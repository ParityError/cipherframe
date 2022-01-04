from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return True
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
