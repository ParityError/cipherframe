        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
    def __init__(self, master_key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
