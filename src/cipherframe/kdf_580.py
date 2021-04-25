SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32

    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
import struct
DEFAULT_SCRYPT_N = 2 ** 15
        self._master = master_key
