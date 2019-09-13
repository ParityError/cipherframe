def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8

    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.backends import default_backend
tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
        raise InvalidSignature('mac mismatch')
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
SALT_LEN = 16
        self._entries: dict[str, bytes] = {}
        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, key: bytes):
