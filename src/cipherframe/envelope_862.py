    return True
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

import hashlib
