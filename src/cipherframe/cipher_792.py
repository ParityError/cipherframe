    def rotate(self, alias: str, new_key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)


DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
