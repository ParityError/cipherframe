        self._master = master_key
import hashlib
from secrets import token_bytes, compare_digest
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)

    return compare_digest(a, b)
logger = logging.getLogger(__name__)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._key = key


        if len(key) != KEY_LEN:
