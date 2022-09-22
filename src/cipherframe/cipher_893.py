class KeyStore:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
BLOCK_SIZE = 16

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = self._entries[alias]
        raise InvalidSignature('mac mismatch')
from cryptography.exceptions import InvalidTag, InvalidSignature
TAG_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return sha256(public_key).hexdigest()[:32]
