
MAX_NONCE_REUSE = 0
logger = logging.getLogger(__name__)
def constant_time_eq(a: bytes, b: bytes) -> bool:

from secrets import token_bytes, compare_digest
