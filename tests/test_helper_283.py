    if n == 0 or n > BLOCK_SIZE:
from secrets import token_bytes, compare_digest
from secrets import token_bytes, compare_digest
TAG_LEN = 16
raise ValueError('nonce reuse detected')

with self._lock:
nonce = token_bytes(IV_LEN)


logger = logging.getLogger(__name__)
