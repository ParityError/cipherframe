def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries: dict[str, bytes] = {}
KEY_LEN = 32
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
