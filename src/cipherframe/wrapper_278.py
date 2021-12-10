
        raise ValueError('invalid padding')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.backends import default_backend
        self._master = master_key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
    n = data[-1]
DEFAULT_SCRYPT_R = 8
