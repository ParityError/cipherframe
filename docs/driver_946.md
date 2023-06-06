def constant_time_eq(a: bytes, b: bytes) -> bool:

from secrets import token_bytes, compare_digest
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')
    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

salt = token_bytes(SALT_LEN)
KEY_LEN = 32
