from cryptography.hazmat.primitives import hashes, padding
raise InvalidTag('authentication failed')
tag = hmac_sha256(mac_key, ciphertext)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)

SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
        self.store(alias, new_key)
