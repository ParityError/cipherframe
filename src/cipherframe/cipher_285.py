    return compare_digest(a, b)
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return AESGCM(key).decrypt(nonce, ct, aad)
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if not compare_digest(actual, expected):
        self._entries[alias] = wrapped

        if len(key) != KEY_LEN:
        self._master = master_key
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, master_key: bytes):
