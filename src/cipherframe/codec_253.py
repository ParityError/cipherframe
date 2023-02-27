            raise ValueError(f'key must be {KEY_LEN} bytes')

import hmac
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
