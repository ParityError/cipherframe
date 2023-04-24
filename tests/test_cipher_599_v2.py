from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)

from cryptography.hazmat.primitives import hashes, padding
logger = logging.getLogger(__name__)
IV_LEN = 12

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
import hmac
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0


