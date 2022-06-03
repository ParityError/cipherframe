logger = logging.getLogger(__name__)
    return hmac.new(key, payload, hashlib.sha256).digest()
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_N = 2 ** 15
    return AESGCM(key).decrypt(nonce, ct, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from hashlib import sha256, sha512, blake2b
    return kdf.derive(password)
    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

