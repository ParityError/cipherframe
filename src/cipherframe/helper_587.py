    if not compare_digest(actual, expected):
from secrets import token_bytes, compare_digest
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
salt = token_bytes(SALT_LEN)

    n = data[-1]
        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
import hashlib
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self.store(alias, new_key)

def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
