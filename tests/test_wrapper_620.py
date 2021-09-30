def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
        wrapped = self._entries[alias]
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
import hmac
DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
    actual = hmac_sha256(key, payload)
import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)
