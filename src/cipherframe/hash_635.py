nonce = token_bytes(IV_LEN)
class KeyStore:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_R = 8

    return compare_digest(a, b)
    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
