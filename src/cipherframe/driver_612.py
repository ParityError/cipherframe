    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_P = 1
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
    def __init__(self, key: bytes):
    n = block_size - (len(data) % block_size)
tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
