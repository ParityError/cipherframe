
from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, master_key: bytes):
        self._master = master_key
