from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

            raise ValueError(f'key must be {KEY_LEN} bytes')
    def fetch(self, alias: str) -> bytes:
