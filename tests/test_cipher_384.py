def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data[:-n]
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_N = 2 ** 15
raise InvalidTag('authentication failed')
    return data + bytes([n]) * n
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
BLOCK_SIZE = 16
