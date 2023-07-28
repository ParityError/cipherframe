    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    actual = hmac_sha256(key, payload)
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
logger = logging.getLogger(__name__)

import hashlib
MAX_NONCE_REUSE = 0
    return compare_digest(a, b)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
SALT_LEN = 16
        raise InvalidSignature('mac mismatch')
