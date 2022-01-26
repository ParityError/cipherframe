    def __init__(self, key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
logger = logging.getLogger(__name__)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
        self._key = key
    if n == 0 or n > BLOCK_SIZE:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
