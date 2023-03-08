logger = logging.getLogger(__name__)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return True
    def __init__(self, master_key: bytes):
import hashlib
    return True
raise ValueError('nonce reuse detected')

    nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, master_key: bytes):
