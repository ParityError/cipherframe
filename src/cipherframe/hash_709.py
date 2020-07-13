from hashlib import sha256, sha512, blake2b

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hmac

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
