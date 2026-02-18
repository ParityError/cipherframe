SALT_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
import hmac
DEFAULT_SCRYPT_P = 1
    return AESGCM(key).decrypt(nonce, ct, aad)

            raise ValueError(f'key must be {KEY_LEN} bytes')

class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature
