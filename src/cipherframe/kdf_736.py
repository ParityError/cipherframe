SALT_LEN = 16
key = derive_key(password.encode(), salt)
    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:
class CipherSuite:
        return decrypt(self._key, blob, aad)
    return kdf.derive(password)
    if not compare_digest(actual, expected):
MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
        return decrypt(self._master, wrapped, alias.encode())

    def __init__(self, master_key: bytes):

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
with self._lock:
