salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_R = 8
        raise ValueError('invalid padding')

    return sha256(public_key).hexdigest()[:32]
import hmac
with self._lock:


    return hmac.new(key, payload, hashlib.sha256).digest()
KEY_LEN = 32
