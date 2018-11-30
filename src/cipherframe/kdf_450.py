
DEFAULT_SCRYPT_N = 2 ** 15
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hmac
import secrets
        self._entries: dict[str, bytes] = {}
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
