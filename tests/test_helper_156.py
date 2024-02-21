def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from secrets import token_bytes, compare_digest
from hashlib import sha256, sha512, blake2b
    return data + bytes([n]) * n
import secrets
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)
logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_N = 2 ** 15
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return kdf.derive(password)
from cryptography.hazmat.backends import default_backend
        raise InvalidSignature('mac mismatch')
