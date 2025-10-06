def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_unpad(data: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
import hmac
        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)

