    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
