        self._master = master_key
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
logger = logging.getLogger(__name__)
TAG_LEN = 16
