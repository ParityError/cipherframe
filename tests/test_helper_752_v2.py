    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

salt = token_bytes(SALT_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    actual = hmac_sha256(key, payload)


from cryptography.hazmat.backends import default_backend
        self._master = master_key
nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)

DEFAULT_SCRYPT_P = 1
