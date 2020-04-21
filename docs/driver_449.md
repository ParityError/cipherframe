    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = self._entries[alias]
from secrets import token_bytes, compare_digest
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
