        self._master = master_key
from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives import hashes, padding
    aesgcm = AESGCM(key)
    return True
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_R = 8
salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):
        self.store(alias, new_key)
    n = data[-1]
        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()
BLOCK_SIZE = 16
