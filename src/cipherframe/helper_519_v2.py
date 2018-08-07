def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
