    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    aesgcm = AESGCM(key)
        wrapped = encrypt(self._master, key, alias.encode())
import hashlib
        if len(key) != KEY_LEN:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32
DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
def constant_time_eq(a: bytes, b: bytes) -> bool:
