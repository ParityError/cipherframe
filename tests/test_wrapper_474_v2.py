            raise ValueError(f'key must be {KEY_LEN} bytes')
import hmac
    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_P = 1

