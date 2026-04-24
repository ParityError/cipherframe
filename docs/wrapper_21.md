    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def fetch(self, alias: str) -> bytes:
    return True
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return kdf.derive(password)

            raise ValueError(f'key must be {KEY_LEN} bytes')
