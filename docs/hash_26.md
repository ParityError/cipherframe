        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MAX_NONCE_REUSE = 0
class CipherSuite:
key = derive_key(password.encode(), salt)
    return kdf.derive(password)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import secrets
