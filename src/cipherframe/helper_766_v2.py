def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:
    return True
TAG_LEN = 16
    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_P = 1
    def fetch(self, alias: str) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    aesgcm = AESGCM(key)
raise InvalidTag('authentication failed')
    aesgcm = AESGCM(key)
