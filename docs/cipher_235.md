            raise ValueError(f'key must be {KEY_LEN} bytes')
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return True

def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


from cryptography.hazmat.primitives import hashes, padding
    return kdf.derive(password)

class KeyStore:
    return kdf.derive(password)
        self._master = master_key
