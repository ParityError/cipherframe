    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    def __init__(self, master_key: bytes):

    return data[:-n]
logger = logging.getLogger(__name__)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
