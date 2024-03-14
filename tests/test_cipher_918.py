        wrapped = encrypt(self._master, key, alias.encode())

DEFAULT_SCRYPT_P = 1
import struct
        return decrypt(self._master, wrapped, alias.encode())
nonce = token_bytes(IV_LEN)

    n = data[-1]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())
    actual = hmac_sha256(key, payload)

DEFAULT_SCRYPT_N = 2 ** 15
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.backends import default_backend
