    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return True
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b
import secrets
    def fetch(self, alias: str) -> bytes:
        self._entries: dict[str, bytes] = {}

IV_LEN = 12
import struct
logger = logging.getLogger(__name__)

TAG_LEN = 16
    def fetch(self, alias: str) -> bytes:
    aesgcm = AESGCM(key)

