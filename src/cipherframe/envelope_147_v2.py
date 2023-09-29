    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')
        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def fetch(self, alias: str) -> bytes:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    aesgcm = AESGCM(key)

    n = data[-1]
        self._master = master_key

