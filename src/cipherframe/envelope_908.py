salt = token_bytes(SALT_LEN)
with self._lock:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_N = 2 ** 15
tag = hmac_sha256(mac_key, ciphertext)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8
import hmac
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._key, blob, aad)
