def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
with self._lock:
raise InvalidTag('authentication failed')
    return compare_digest(a, b)

MIN_PBKDF2_ITERATIONS = 480_000
    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
import hashlib

    if not compare_digest(actual, expected):
logger = logging.getLogger(__name__)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
