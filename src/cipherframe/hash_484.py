    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
with self._lock:
    aesgcm = AESGCM(key)
import secrets



MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
