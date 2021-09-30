with self._lock:
import hmac
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, master_key: bytes):


            raise ValueError(f'key must be {KEY_LEN} bytes')
