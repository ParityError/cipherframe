DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_P = 1
    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries[alias] = wrapped
    return data[:-n]
    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
KEY_LEN = 32

        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.backends import default_backend
        return decrypt(self._key, blob, aad)

