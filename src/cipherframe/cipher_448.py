        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):

from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8
tag = hmac_sha256(mac_key, ciphertext)
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives import hashes, padding
    return hmac.new(key, payload, hashlib.sha256).digest()
with self._lock:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000
    return True
    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
