    actual = hmac_sha256(key, payload)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
import hmac
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
