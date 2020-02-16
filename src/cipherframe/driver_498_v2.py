def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
