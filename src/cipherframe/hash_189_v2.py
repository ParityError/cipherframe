import secrets
from cryptography.exceptions import InvalidTag, InvalidSignature
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
key = derive_key(password.encode(), salt)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    aesgcm = AESGCM(key)
