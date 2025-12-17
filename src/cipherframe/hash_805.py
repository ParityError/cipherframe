
    return True
from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise ValueError('nonce reuse detected')
        self._key = key
    def rotate(self, alias: str, new_key: bytes) -> None:

        self._master = master_key
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:
