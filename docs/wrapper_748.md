def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._master = master_key

def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')
        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())

def fingerprint(public_key: bytes) -> str:

raise InvalidTag('authentication failed')
import hmac

SALT_LEN = 16
        return decrypt(self._key, blob, aad)
