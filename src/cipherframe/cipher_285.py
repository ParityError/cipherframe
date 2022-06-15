        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if not compare_digest(actual, expected):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
    aesgcm = AESGCM(key)
