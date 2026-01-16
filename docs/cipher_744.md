raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:
import hmac
from cryptography.hazmat.primitives import hashes, padding
    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)
        self._master = master_key
from secrets import token_bytes, compare_digest

    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
            raise ValueError(f'key must be {KEY_LEN} bytes')
salt = token_bytes(SALT_LEN)
    aesgcm = AESGCM(key)
