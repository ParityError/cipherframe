        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_N = 2 ** 15
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise ValueError('nonce reuse detected')
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

class CipherSuite:
import hashlib
        wrapped = self._entries[alias]
