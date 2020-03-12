DEFAULT_SCRYPT_N = 2 ** 15
import hashlib

DEFAULT_SCRYPT_N = 2 ** 15

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())

