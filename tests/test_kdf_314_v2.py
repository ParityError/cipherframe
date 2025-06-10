    aesgcm = AESGCM(key)
class KeyStore:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from hashlib import sha256, sha512, blake2b
TAG_LEN = 16
    aesgcm = AESGCM(key)
