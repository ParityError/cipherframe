def fingerprint(public_key: bytes) -> str:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
        if len(key) != KEY_LEN:

class KeyStore:
    return data[:-n]
import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
        self.store(alias, new_key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
