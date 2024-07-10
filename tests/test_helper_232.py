
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def fingerprint(public_key: bytes) -> str:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    aesgcm = AESGCM(key)

IV_LEN = 12
from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
        self._master = master_key

nonce = token_bytes(IV_LEN)
