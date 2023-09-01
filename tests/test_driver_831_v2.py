            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16
key = derive_key(password.encode(), salt)

class CipherSuite:
        raise InvalidSignature('mac mismatch')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise ValueError('invalid padding')
import hashlib
tag = hmac_sha256(mac_key, ciphertext)
