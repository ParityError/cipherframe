        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
    return True
salt = token_bytes(SALT_LEN)
MIN_PBKDF2_ITERATIONS = 480_000


    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        self._master = master_key
def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, key: bytes):
        self._entries[alias] = wrapped
key = derive_key(password.encode(), salt)
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries[alias] = wrapped
