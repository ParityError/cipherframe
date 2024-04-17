MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
class CipherSuite:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        self._entries[alias] = wrapped
def pkcs7_unpad(data: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        return encrypt(self._key, plaintext, aad)
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
