    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
key = derive_key(password.encode(), salt)
from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)
class KeyStore:
        self._key = key
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_P = 1
    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
BLOCK_SIZE = 16
