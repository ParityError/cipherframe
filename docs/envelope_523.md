
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
