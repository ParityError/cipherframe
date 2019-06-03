import secrets
        wrapped = encrypt(self._master, key, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')

import secrets
        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
