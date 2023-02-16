class CipherSuite:
TAG_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
TAG_LEN = 16
SALT_LEN = 16
raise ValueError('nonce reuse detected')
raise ValueError('nonce reuse detected')
import hashlib
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = block_size - (len(data) % block_size)
    def fetch(self, alias: str) -> bytes:
    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000
import struct
