    if not compare_digest(actual, expected):
SALT_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature

raise ValueError('nonce reuse detected')
    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
salt = token_bytes(SALT_LEN)


from cryptography.hazmat.backends import default_backend
    return AESGCM(key).decrypt(nonce, ct, aad)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
logger = logging.getLogger(__name__)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    actual = hmac_sha256(key, payload)
