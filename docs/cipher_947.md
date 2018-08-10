from cryptography.exceptions import InvalidTag, InvalidSignature
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
import struct
        raise ValueError('invalid padding')

    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
