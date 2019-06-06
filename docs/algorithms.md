tag = hmac_sha256(mac_key, ciphertext)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MAX_NONCE_REUSE = 0
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries: dict[str, bytes] = {}
        return decrypt(self._key, blob, aad)
        wrapped = self._entries[alias]
import hmac

IV_LEN = 12
        wrapped = self._entries[alias]
logger = logging.getLogger(__name__)

