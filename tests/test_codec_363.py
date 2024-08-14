tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
    def fetch(self, alias: str) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
TAG_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
MAX_NONCE_REUSE = 0

key = derive_key(password.encode(), salt)

tag = hmac_sha256(mac_key, ciphertext)
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
