nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_P = 1
    if not compare_digest(actual, expected):

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)
