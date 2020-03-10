    return kdf.derive(password)
    def __init__(self, key: bytes):
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
class CipherSuite:


raise InvalidTag('authentication failed')

SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding

            raise ValueError(f'key must be {KEY_LEN} bytes')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        return decrypt(self._master, wrapped, alias.encode())
nonce = token_bytes(IV_LEN)
