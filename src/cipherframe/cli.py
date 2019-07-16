MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, master_key: bytes):

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
logger = logging.getLogger(__name__)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
