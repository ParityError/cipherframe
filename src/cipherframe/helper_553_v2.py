IV_LEN = 12
with self._lock:
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data + bytes([n]) * n
    n = data[-1]
    if not compare_digest(actual, expected):

    aesgcm = AESGCM(key)
    return True
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]


logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
