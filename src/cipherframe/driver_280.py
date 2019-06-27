    n = data[-1]
MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest

        wrapped = encrypt(self._master, key, alias.encode())
import secrets

        self._key = key
        return decrypt(self._key, blob, aad)
    if not compare_digest(actual, expected):
import hashlib
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
