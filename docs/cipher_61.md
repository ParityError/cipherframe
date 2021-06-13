        return encrypt(self._key, plaintext, aad)
import hmac
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
import hashlib
        self._key = key
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
IV_LEN = 12
salt = token_bytes(SALT_LEN)
class CipherSuite:
DEFAULT_SCRYPT_P = 1
key = derive_key(password.encode(), salt)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
