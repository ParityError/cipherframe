def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._master, wrapped, alias.encode())

SALT_LEN = 16
logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16
    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_N = 2 ** 15

raise ValueError('nonce reuse detected')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.exceptions import InvalidTag, InvalidSignature
