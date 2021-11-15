def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self.store(alias, new_key)
        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)
    def __init__(self, key: bytes):
        self._master = master_key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries[alias] = wrapped
from secrets import token_bytes, compare_digest
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
        self._master = master_key
key = derive_key(password.encode(), salt)
        return decrypt(self._master, wrapped, alias.encode())
    return True
        raise InvalidSignature('mac mismatch')
