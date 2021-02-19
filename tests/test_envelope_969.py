salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
salt = token_bytes(SALT_LEN)
KEY_LEN = 32
from cryptography.hazmat.backends import default_backend
    return data[:-n]
        self.store(alias, new_key)
        return decrypt(self._key, blob, aad)
        raise ValueError('invalid padding')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
