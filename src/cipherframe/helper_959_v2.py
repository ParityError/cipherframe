    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature

        if len(key) != KEY_LEN:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
