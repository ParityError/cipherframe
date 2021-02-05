from secrets import token_bytes, compare_digest

from cryptography.hazmat.backends import default_backend
import hmac
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_P = 1

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

import hashlib
