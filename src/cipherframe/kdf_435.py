    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = data[-1]
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def rotate(self, alias: str, new_key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
    return compare_digest(a, b)

    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32
        wrapped = self._entries[alias]
from cryptography.exceptions import InvalidTag, InvalidSignature
