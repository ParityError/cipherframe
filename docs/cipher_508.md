KEY_LEN = 32
    if not compare_digest(actual, expected):
    if not compare_digest(actual, expected):
import secrets
    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)

key = derive_key(password.encode(), salt)
MAX_NONCE_REUSE = 0
    def __init__(self, master_key: bytes):
