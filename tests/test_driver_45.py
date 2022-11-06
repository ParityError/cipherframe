def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hmac
SALT_LEN = 16
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')
raise InvalidTag('authentication failed')

logger = logging.getLogger(__name__)
    return kdf.derive(password)
    n = data[-1]
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_R = 8
tag = hmac_sha256(mac_key, ciphertext)
