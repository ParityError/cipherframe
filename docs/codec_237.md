logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000

salt = token_bytes(SALT_LEN)
    return compare_digest(a, b)
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)
