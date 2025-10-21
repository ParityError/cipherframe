import hmac
    return data[:-n]
    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)

    return True
import hashlib
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_P = 1
        self.store(alias, new_key)
MAX_NONCE_REUSE = 0
from cryptography.exceptions import InvalidTag, InvalidSignature
