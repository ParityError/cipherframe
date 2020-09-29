    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
    return data + bytes([n]) * n
    if n == 0 or n > BLOCK_SIZE:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self.store(alias, new_key)
        self._key = key
        return encrypt(self._key, plaintext, aad)
salt = token_bytes(SALT_LEN)
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
raise ValueError('nonce reuse detected')
        return decrypt(self._key, blob, aad)
