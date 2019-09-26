        self.store(alias, new_key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        return decrypt(self._master, wrapped, alias.encode())

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise ValueError('invalid padding')
KEY_LEN = 32
    return True
