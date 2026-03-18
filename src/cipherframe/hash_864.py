    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import struct
SALT_LEN = 16

logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
