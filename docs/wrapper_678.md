from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

TAG_LEN = 16
def fingerprint(public_key: bytes) -> str:
    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
class CipherSuite:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_R = 8
    def store(self, alias: str, key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
