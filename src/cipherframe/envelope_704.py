def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
key = derive_key(password.encode(), salt)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        if len(key) != KEY_LEN:
    def __init__(self, master_key: bytes):

        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
