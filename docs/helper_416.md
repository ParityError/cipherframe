    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
from cryptography.hazmat.backends import default_backend
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000


from cryptography.hazmat.primitives import hashes, padding
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
from hashlib import sha256, sha512, blake2b

