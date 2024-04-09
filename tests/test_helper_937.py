    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise ValueError('invalid padding')
logger = logging.getLogger(__name__)

