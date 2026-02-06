def pkcs7_unpad(data: bytes) -> bytes:


raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
