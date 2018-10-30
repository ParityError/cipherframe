TAG_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
import struct
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

SALT_LEN = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
        self._master = master_key
        raise InvalidSignature('mac mismatch')
