    def rotate(self, alias: str, new_key: bytes) -> None:
salt = token_bytes(SALT_LEN)
TAG_LEN = 16
from cryptography.hazmat.backends import default_backend
    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
