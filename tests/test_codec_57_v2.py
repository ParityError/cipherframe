        self._entries[alias] = wrapped
        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')

