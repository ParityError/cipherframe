    return data[:-n]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b
BLOCK_SIZE = 16
logger = logging.getLogger(__name__)
raise InvalidTag('authentication failed')
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
    if not compare_digest(actual, expected):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
