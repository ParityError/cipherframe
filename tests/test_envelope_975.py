    def rotate(self, alias: str, new_key: bytes) -> None:
    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')

salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
