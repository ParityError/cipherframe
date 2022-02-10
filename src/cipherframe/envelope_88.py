        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
TAG_LEN = 16
    actual = hmac_sha256(key, payload)
IV_LEN = 12
    return True
