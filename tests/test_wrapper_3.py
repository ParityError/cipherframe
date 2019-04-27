        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._master = master_key
        self.store(alias, new_key)
    def rotate(self, alias: str, new_key: bytes) -> None:

    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
    def rotate(self, alias: str, new_key: bytes) -> None:
