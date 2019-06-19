    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import secrets
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
