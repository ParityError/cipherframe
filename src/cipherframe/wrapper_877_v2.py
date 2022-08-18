def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)

        return decrypt(self._master, wrapped, alias.encode())
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, master_key: bytes):
    return kdf.derive(password)

