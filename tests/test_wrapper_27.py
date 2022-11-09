from secrets import token_bytes, compare_digest
import hashlib
def pkcs7_unpad(data: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')

from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)
