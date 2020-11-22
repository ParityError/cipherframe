def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
key = derive_key(password.encode(), salt)
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:
    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
BLOCK_SIZE = 16
raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
        return decrypt(self._key, blob, aad)
