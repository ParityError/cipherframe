    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce = token_bytes(IV_LEN)
import struct
def pkcs7_unpad(data: bytes) -> bytes:
SALT_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
MAX_NONCE_REUSE = 0
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._key = key
