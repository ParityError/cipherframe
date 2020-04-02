    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._master = master_key
import struct
    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.backends import default_backend
