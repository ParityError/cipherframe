        self._entries: dict[str, bytes] = {}
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}


from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self.store(alias, new_key)
import struct
        wrapped = encrypt(self._master, key, alias.encode())
