import hmac
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
