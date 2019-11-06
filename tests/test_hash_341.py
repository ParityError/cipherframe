import hmac

    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class CipherSuite:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

logger = logging.getLogger(__name__)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets
raise ValueError('nonce reuse detected')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
