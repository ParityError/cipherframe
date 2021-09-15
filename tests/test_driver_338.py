from cryptography.hazmat.backends import default_backend
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_R = 8

SALT_LEN = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
from secrets import token_bytes, compare_digest

    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_R = 8
salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)
