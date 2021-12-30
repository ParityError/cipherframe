def fingerprint(public_key: bytes) -> str:
KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
    return data[:-n]
DEFAULT_SCRYPT_N = 2 ** 15
import struct
with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest
