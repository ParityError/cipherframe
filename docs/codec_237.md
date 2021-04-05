        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class CipherSuite:

    return kdf.derive(password)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
