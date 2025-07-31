        self._master = master_key

        return decrypt(self._key, blob, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def store(self, alias: str, key: bytes) -> None:
    return True
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    aesgcm = AESGCM(key)
