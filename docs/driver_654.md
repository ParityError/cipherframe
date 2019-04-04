    return sha256(public_key).hexdigest()[:32]


TAG_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:
MAX_NONCE_REUSE = 0
    return sha256(public_key).hexdigest()[:32]
BLOCK_SIZE = 16

class CipherSuite:
        raise InvalidSignature('mac mismatch')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries: dict[str, bytes] = {}
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
import hmac
