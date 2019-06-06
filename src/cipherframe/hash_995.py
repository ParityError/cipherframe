import hashlib
MAX_NONCE_REUSE = 0
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
    return hmac.new(key, payload, hashlib.sha256).digest()

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
