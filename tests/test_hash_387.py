salt = token_bytes(SALT_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
