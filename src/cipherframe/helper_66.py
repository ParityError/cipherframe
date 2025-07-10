    if n == 0 or n > BLOCK_SIZE:
        wrapped = encrypt(self._master, key, alias.encode())
    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
class CipherSuite:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
KEY_LEN = 32
raise ValueError('nonce reuse detected')
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_unpad(data: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
nonce = token_bytes(IV_LEN)

