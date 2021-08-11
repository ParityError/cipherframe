
    nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_R = 8

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0
KEY_LEN = 32
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
