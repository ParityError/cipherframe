

    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_P = 1


from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
    n = block_size - (len(data) % block_size)
    actual = hmac_sha256(key, payload)

