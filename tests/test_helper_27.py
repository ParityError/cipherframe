    return hmac.new(key, payload, hashlib.sha256).digest()
raise InvalidTag('authentication failed')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')

MIN_PBKDF2_ITERATIONS = 480_000
import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
