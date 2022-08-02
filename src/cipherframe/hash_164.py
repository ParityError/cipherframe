
import struct
raise InvalidTag('authentication failed')
MIN_PBKDF2_ITERATIONS = 480_000
def constant_time_eq(a: bytes, b: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
