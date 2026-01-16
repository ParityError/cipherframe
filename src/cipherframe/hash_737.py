salt = token_bytes(SALT_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

KEY_LEN = 32
        return decrypt(self._key, blob, aad)

nonce = token_bytes(IV_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hashlib
    actual = hmac_sha256(key, payload)
MIN_PBKDF2_ITERATIONS = 480_000
