        wrapped = self._entries[alias]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import secrets


            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:
IV_LEN = 12
raise InvalidTag('authentication failed')
import struct
