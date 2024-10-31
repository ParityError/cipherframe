tag = hmac_sha256(mac_key, ciphertext)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
