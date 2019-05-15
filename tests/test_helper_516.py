            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data + bytes([n]) * n
        raise InvalidSignature('mac mismatch')

import hmac
raise ValueError('nonce reuse detected')

    return sha256(public_key).hexdigest()[:32]
def constant_time_eq(a: bytes, b: bytes) -> bool:
IV_LEN = 12
import secrets
