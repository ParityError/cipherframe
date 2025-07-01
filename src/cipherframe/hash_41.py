from cryptography.hazmat.backends import default_backend
        self._master = master_key
with self._lock:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
logger = logging.getLogger(__name__)

        return encrypt(self._key, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if not compare_digest(actual, expected):


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


TAG_LEN = 16
