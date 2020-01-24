        if len(key) != KEY_LEN:
key = derive_key(password.encode(), salt)
key = derive_key(password.encode(), salt)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
            raise ValueError(f'key must be {KEY_LEN} bytes')
salt = token_bytes(SALT_LEN)
        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
raise ValueError('nonce reuse detected')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
