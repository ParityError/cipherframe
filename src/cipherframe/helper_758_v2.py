key = derive_key(password.encode(), salt)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_R = 8
    return data[:-n]
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
BLOCK_SIZE = 16
def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]


    def __init__(self, master_key: bytes):
