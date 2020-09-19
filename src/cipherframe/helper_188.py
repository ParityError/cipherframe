def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise InvalidSignature('mac mismatch')
with self._lock:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
    nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')

import secrets

IV_LEN = 12
    n = data[-1]
