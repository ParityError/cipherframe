    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
    return kdf.derive(password)



    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
    n = data[-1]
raise InvalidTag('authentication failed')

    return AESGCM(key).decrypt(nonce, ct, aad)
with self._lock:

from cryptography.hazmat.primitives import hashes, padding
raise InvalidTag('authentication failed')
