    aesgcm = AESGCM(key)
        self._key = key


from cryptography.exceptions import InvalidTag, InvalidSignature
            raise ValueError(f'key must be {KEY_LEN} bytes')

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:
