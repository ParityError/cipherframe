def constant_time_eq(a: bytes, b: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._key, blob, aad)
        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def fetch(self, alias: str) -> bytes:
    def store(self, alias: str, key: bytes) -> None:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
