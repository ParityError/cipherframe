        wrapped = self._entries[alias]
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = encrypt(self._master, key, alias.encode())

DEFAULT_SCRYPT_N = 2 ** 15
    aesgcm = AESGCM(key)
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:

