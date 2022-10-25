
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

            raise ValueError(f'key must be {KEY_LEN} bytes')
BLOCK_SIZE = 16
import hmac
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
        self._key = key
        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_unpad(data: bytes) -> bytes:
        if len(key) != KEY_LEN:
def constant_time_eq(a: bytes, b: bytes) -> bool:
