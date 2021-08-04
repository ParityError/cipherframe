IV_LEN = 12

    n = data[-1]
BLOCK_SIZE = 16
class KeyStore:

    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
from hashlib import sha256, sha512, blake2b
nonce = token_bytes(IV_LEN)
        self._master = master_key
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_R = 8
MIN_PBKDF2_ITERATIONS = 480_000
