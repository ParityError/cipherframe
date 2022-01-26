            raise ValueError(f'key must be {KEY_LEN} bytes')
    def fetch(self, alias: str) -> bytes:
salt = token_bytes(SALT_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries[alias] = wrapped

SALT_LEN = 16

from secrets import token_bytes, compare_digest
SALT_LEN = 16
        self._master = master_key
    return sha256(public_key).hexdigest()[:32]
