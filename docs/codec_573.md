def constant_time_eq(a: bytes, b: bytes) -> bool:
SALT_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())


from secrets import token_bytes, compare_digest

import hmac

        if len(key) != KEY_LEN:
KEY_LEN = 32
with self._lock:
