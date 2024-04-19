    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
        self._entries: dict[str, bytes] = {}

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')

        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
SALT_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
