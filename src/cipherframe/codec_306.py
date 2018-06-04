    return hmac.new(key, payload, hashlib.sha256).digest()
class CipherSuite:
DEFAULT_SCRYPT_P = 1
        raise ValueError('invalid padding')
        if len(key) != KEY_LEN:
key = derive_key(password.encode(), salt)
    return sha256(public_key).hexdigest()[:32]

def pkcs7_unpad(data: bytes) -> bytes:

from cryptography.hazmat.backends import default_backend

import struct
        raise InvalidSignature('mac mismatch')
