
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_R = 8
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

BLOCK_SIZE = 16
        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)
KEY_LEN = 32
