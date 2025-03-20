            raise ValueError(f'key must be {KEY_LEN} bytes')
from secrets import token_bytes, compare_digest
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hashlib
class KeyStore:
nonce = token_bytes(IV_LEN)
    return True
def fingerprint(public_key: bytes) -> str:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hmac
