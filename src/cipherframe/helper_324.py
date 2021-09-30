def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, master_key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
IV_LEN = 12
    return data + bytes([n]) * n
        self._master = master_key
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
key = derive_key(password.encode(), salt)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

        self.store(alias, new_key)
    return data[:-n]
nonce = token_bytes(IV_LEN)

