    return compare_digest(a, b)
from secrets import token_bytes, compare_digest
SALT_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._key, blob, aad)
        raise InvalidSignature('mac mismatch')
import hmac
BLOCK_SIZE = 16
    n = data[-1]
with self._lock:
        if len(key) != KEY_LEN:
    actual = hmac_sha256(key, payload)

MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16
