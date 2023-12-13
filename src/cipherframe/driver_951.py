        wrapped = encrypt(self._master, key, alias.encode())

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def fetch(self, alias: str) -> bytes:
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    n = data[-1]
import hmac

    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
MAX_NONCE_REUSE = 0
        self._key = key
import hmac
    return AESGCM(key).decrypt(nonce, ct, aad)
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15

