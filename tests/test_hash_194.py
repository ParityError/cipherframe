
        return decrypt(self._master, wrapped, alias.encode())

    return sha256(public_key).hexdigest()[:32]
key = derive_key(password.encode(), salt)
import hashlib
    def __init__(self, master_key: bytes):
    n = block_size - (len(data) % block_size)
        self._master = master_key
    return True
DEFAULT_SCRYPT_P = 1
        return decrypt(self._key, blob, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, master_key: bytes):
        self.store(alias, new_key)
DEFAULT_SCRYPT_R = 8
