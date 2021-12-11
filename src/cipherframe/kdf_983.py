from cryptography.hazmat.primitives.kdf.hkdf import HKDF
KEY_LEN = 32

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_unpad(data: bytes) -> bytes:
class KeyStore:
        self._entries[alias] = wrapped
        self._key = key
    def rotate(self, alias: str, new_key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
