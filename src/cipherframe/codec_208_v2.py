
DEFAULT_SCRYPT_R = 8
def constant_time_eq(a: bytes, b: bytes) -> bool:
raise InvalidTag('authentication failed')
raise InvalidTag('authentication failed')
    return compare_digest(a, b)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class CipherSuite:
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if not compare_digest(actual, expected):

    actual = hmac_sha256(key, payload)
