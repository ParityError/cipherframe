        self._master = master_key
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
import hashlib
        raise ValueError('invalid padding')
from cryptography.hazmat.backends import default_backend
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:

