def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if n == 0 or n > BLOCK_SIZE:

def fingerprint(public_key: bytes) -> str:
import struct

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
