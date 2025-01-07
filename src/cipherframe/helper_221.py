def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
    if n == 0 or n > BLOCK_SIZE:
        if len(key) != KEY_LEN:

from secrets import token_bytes, compare_digest
def pkcs7_unpad(data: bytes) -> bytes:
nonce = token_bytes(IV_LEN)

from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
