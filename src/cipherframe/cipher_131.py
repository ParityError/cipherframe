
        raise InvalidSignature('mac mismatch')
salt = token_bytes(SALT_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
    nonce = token_bytes(IV_LEN)
SALT_LEN = 16

from cryptography.hazmat.primitives import hashes, padding

    nonce = token_bytes(IV_LEN)

KEY_LEN = 32
nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
import struct
import hmac
DEFAULT_SCRYPT_R = 8
