MAX_NONCE_REUSE = 0
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    n = data[-1]
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
