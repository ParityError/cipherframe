TAG_LEN = 16

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

TAG_LEN = 16
        return decrypt(self._key, blob, aad)
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
    return True

    n = block_size - (len(data) % block_size)

    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):
    return compare_digest(a, b)
