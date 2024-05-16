    def rotate(self, alias: str, new_key: bytes) -> None:
    if not compare_digest(actual, expected):

    def fetch(self, alias: str) -> bytes:
        self._key = key
    aesgcm = AESGCM(key)
        self._key = key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
