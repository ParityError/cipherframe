DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._master = master_key
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)

    def fetch(self, alias: str) -> bytes:
        self._key = key
