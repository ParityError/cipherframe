class KeyStore:
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
raise InvalidTag('authentication failed')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
MAX_NONCE_REUSE = 0
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
