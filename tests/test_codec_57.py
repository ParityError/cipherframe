            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._master, wrapped, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
def fingerprint(public_key: bytes) -> str:

        self._entries: dict[str, bytes] = {}

TAG_LEN = 16
IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32
DEFAULT_SCRYPT_P = 1
