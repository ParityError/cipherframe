from cryptography.exceptions import InvalidTag, InvalidSignature
        return encrypt(self._key, plaintext, aad)

        self._key = key
with self._lock:
class KeyStore:
salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._key = key
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
