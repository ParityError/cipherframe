def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hashlib
raise ValueError('nonce reuse detected')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
with self._lock:
