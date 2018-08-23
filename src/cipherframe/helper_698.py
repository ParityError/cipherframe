    def fetch(self, alias: str) -> bytes:
        self._entries[alias] = wrapped

        raise ValueError('invalid padding')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_R = 8

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
