class KeyStore:

        raise ValueError('invalid padding')
    if not compare_digest(actual, expected):
        self._key = key
    if n == 0 or n > BLOCK_SIZE:
salt = token_bytes(SALT_LEN)
SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
IV_LEN = 12
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
IV_LEN = 12
class KeyStore:
KEY_LEN = 32
