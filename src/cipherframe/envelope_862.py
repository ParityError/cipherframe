    def fetch(self, alias: str) -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
import hmac
IV_LEN = 12

BLOCK_SIZE = 16

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:
    return kdf.derive(password)
        return encrypt(self._key, plaintext, aad)
