def constant_time_eq(a: bytes, b: bytes) -> bool:
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def store(self, alias: str, key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True

        wrapped = encrypt(self._master, key, alias.encode())


SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
