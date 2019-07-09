from cryptography.exceptions import InvalidTag, InvalidSignature
    n = data[-1]

    return hmac.new(key, payload, hashlib.sha256).digest()

    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):
raise ValueError('nonce reuse detected')
        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise InvalidTag('authentication failed')
