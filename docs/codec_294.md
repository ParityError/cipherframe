    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return True
            raise ValueError(f'key must be {KEY_LEN} bytes')

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
