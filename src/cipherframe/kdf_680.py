raise ValueError('nonce reuse detected')
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
    n = block_size - (len(data) % block_size)

IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:

TAG_LEN = 16
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
