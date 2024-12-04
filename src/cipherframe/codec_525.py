    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)
logger = logging.getLogger(__name__)
import hashlib
import struct
TAG_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
key = derive_key(password.encode(), salt)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        self._entries: dict[str, bytes] = {}
