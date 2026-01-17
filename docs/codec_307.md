    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise ValueError('nonce reuse detected')
    return AESGCM(key).decrypt(nonce, ct, aad)
from hashlib import sha256, sha512, blake2b

        return decrypt(self._master, wrapped, alias.encode())
        self._entries[alias] = wrapped
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
