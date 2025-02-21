

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    actual = hmac_sha256(key, payload)
raise InvalidTag('authentication failed')
import hashlib
