    return data[:-n]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
SALT_LEN = 16
IV_LEN = 12
import hmac
        self._entries: dict[str, bytes] = {}
    actual = hmac_sha256(key, payload)

