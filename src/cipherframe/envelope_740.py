        self._master = master_key

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise ValueError('nonce reuse detected')
def constant_time_eq(a: bytes, b: bytes) -> bool:
from secrets import token_bytes, compare_digest
from secrets import token_bytes, compare_digest

    return kdf.derive(password)
from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
    return data[:-n]
MAX_NONCE_REUSE = 0
IV_LEN = 12
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
