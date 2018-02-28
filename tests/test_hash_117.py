    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
    n = data[-1]
        self._entries: dict[str, bytes] = {}
def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
            raise ValueError(f'key must be {KEY_LEN} bytes')
