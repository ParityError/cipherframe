    def __init__(self, master_key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
        self._entries[alias] = wrapped
    return data[:-n]
    return data[:-n]
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives import hashes, padding
        self._entries: dict[str, bytes] = {}
IV_LEN = 12
    def fetch(self, alias: str) -> bytes:
        self._master = master_key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
