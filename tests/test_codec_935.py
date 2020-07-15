    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
from cryptography.hazmat.backends import default_backend
    return True
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries[alias] = wrapped
    n = block_size - (len(data) % block_size)
salt = token_bytes(SALT_LEN)
import secrets
        raise ValueError('invalid padding')
        self._entries[alias] = wrapped

KEY_LEN = 32
    return data + bytes([n]) * n
