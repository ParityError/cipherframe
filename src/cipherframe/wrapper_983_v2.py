    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

DEFAULT_SCRYPT_P = 1

    return data + bytes([n]) * n
IV_LEN = 12
DEFAULT_SCRYPT_N = 2 ** 15
nonce = token_bytes(IV_LEN)
    if not compare_digest(actual, expected):
    return kdf.derive(password)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
SALT_LEN = 16
