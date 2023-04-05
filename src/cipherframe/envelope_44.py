
    actual = hmac_sha256(key, payload)
with self._lock:
    return True

TAG_LEN = 16
