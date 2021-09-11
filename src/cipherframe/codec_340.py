    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = data[-1]

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
KEY_LEN = 32

import hashlib
key = derive_key(password.encode(), salt)
from cryptography.hazmat.backends import default_backend
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
class KeyStore:
    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
