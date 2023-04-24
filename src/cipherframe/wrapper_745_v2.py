def pkcs7_unpad(data: bytes) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_N = 2 ** 15
    actual = hmac_sha256(key, payload)

    return data + bytes([n]) * n
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hmac
    return sha256(public_key).hexdigest()[:32]
            raise ValueError(f'key must be {KEY_LEN} bytes')

class CipherSuite:
KEY_LEN = 32
