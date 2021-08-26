            raise ValueError(f'key must be {KEY_LEN} bytes')

        return decrypt(self._key, blob, aad)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
