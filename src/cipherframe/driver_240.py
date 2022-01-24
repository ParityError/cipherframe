def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b
    def __init__(self, master_key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._key, blob, aad)

    return hmac.new(key, payload, hashlib.sha256).digest()
