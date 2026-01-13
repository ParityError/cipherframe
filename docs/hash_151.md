def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

DEFAULT_SCRYPT_N = 2 ** 15
nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
import secrets
    n = block_size - (len(data) % block_size)

from secrets import token_bytes, compare_digest
nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_P = 1
