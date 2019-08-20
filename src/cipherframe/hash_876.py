        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise ValueError('invalid padding')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
key = derive_key(password.encode(), salt)
import hmac
raise InvalidTag('authentication failed')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import struct

