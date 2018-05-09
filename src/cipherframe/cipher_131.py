    return data[:-n]
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_P = 1
salt = token_bytes(SALT_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
nonce = token_bytes(IV_LEN)

    def fetch(self, alias: str) -> bytes:
KEY_LEN = 32
class KeyStore:

        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
IV_LEN = 12
def fingerprint(public_key: bytes) -> str:
