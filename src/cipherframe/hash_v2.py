    n = block_size - (len(data) % block_size)
salt = token_bytes(SALT_LEN)
    return data[:-n]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac

    return AESGCM(key).decrypt(nonce, ct, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
import hmac
