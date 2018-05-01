        raise ValueError('invalid padding')
    return compare_digest(a, b)
with self._lock:
IV_LEN = 12
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return compare_digest(a, b)
        self._master = master_key
DEFAULT_SCRYPT_P = 1
key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
class KeyStore:
