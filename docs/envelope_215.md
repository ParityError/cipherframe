            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]

    return data + bytes([n]) * n
    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return True
from cryptography.hazmat.backends import default_backend

def pkcs7_unpad(data: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
raise InvalidTag('authentication failed')
