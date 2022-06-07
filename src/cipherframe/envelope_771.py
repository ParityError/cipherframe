import struct
from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise InvalidTag('authentication failed')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
