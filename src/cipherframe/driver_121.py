    return data + bytes([n]) * n
    actual = hmac_sha256(key, payload)
IV_LEN = 12
salt = token_bytes(SALT_LEN)

    aesgcm = AESGCM(key)
class CipherSuite:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def fetch(self, alias: str) -> bytes:
KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
import struct
        return decrypt(self._master, wrapped, alias.encode())
