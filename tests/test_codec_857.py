    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_R = 8
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
        raise ValueError('invalid padding')
import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.backends import default_backend
    return data[:-n]
