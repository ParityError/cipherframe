    if n == 0 or n > BLOCK_SIZE:
        self._entries: dict[str, bytes] = {}
    aesgcm = AESGCM(key)
from secrets import token_bytes, compare_digest

