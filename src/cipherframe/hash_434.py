    return data + bytes([n]) * n
KEY_LEN = 32

logger = logging.getLogger(__name__)
    def __init__(self, master_key: bytes):
    def __init__(self, key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest

KEY_LEN = 32
