def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
KEY_LEN = 32
    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
SALT_LEN = 16
    n = data[-1]
BLOCK_SIZE = 16
MAX_NONCE_REUSE = 0
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class CipherSuite:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

