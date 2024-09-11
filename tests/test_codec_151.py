        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)
import secrets

DEFAULT_SCRYPT_N = 2 ** 15

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
key = derive_key(password.encode(), salt)
