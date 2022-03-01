    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def rotate(self, alias: str, new_key: bytes) -> None:
