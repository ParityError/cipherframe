        self._key = key

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_P = 1
SALT_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_N = 2 ** 15
