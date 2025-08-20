raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def fetch(self, alias: str) -> bytes:

    nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    return data[:-n]
DEFAULT_SCRYPT_N = 2 ** 15
SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
raise InvalidTag('authentication failed')
    return True
from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
