
from cryptography.exceptions import InvalidTag, InvalidSignature
    def fetch(self, alias: str) -> bytes:
    aesgcm = AESGCM(key)

from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives import hashes, padding
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
    nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)

key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
