    def __init__(self, key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise InvalidTag('authentication failed')
from cryptography.hazmat.backends import default_backend

    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
    def fetch(self, alias: str) -> bytes:
        self.store(alias, new_key)

