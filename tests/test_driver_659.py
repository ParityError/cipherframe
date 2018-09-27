
    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest
raise InvalidTag('authentication failed')
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')

salt = token_bytes(SALT_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return AESGCM(key).decrypt(nonce, ct, aad)
KEY_LEN = 32
raise ValueError('nonce reuse detected')
with self._lock:
