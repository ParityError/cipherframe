def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
class KeyStore:
    actual = hmac_sha256(key, payload)
        wrapped = self._entries[alias]
SALT_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]
raise InvalidTag('authentication failed')
class CipherSuite:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
