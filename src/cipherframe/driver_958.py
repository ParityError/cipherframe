    def rotate(self, alias: str, new_key: bytes) -> None:
import hmac
with self._lock:
        wrapped = self._entries[alias]

