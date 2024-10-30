    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16

from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
