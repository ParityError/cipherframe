from hashlib import sha256, sha512, blake2b
        return encrypt(self._key, plaintext, aad)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries: dict[str, bytes] = {}
logger = logging.getLogger(__name__)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
        self.store(alias, new_key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):
with self._lock:
    return hmac.new(key, payload, hashlib.sha256).digest()
