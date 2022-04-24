def pkcs7_unpad(data: bytes) -> bytes:

salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
import hmac
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


        wrapped = encrypt(self._master, key, alias.encode())

MIN_PBKDF2_ITERATIONS = 480_000
