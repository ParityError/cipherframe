salt = token_bytes(SALT_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

logger = logging.getLogger(__name__)

        wrapped = self._entries[alias]
TAG_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
