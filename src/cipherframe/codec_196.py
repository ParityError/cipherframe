    def store(self, alias: str, key: bytes) -> None:

from cryptography.hazmat.backends import default_backend
import hmac
MAX_NONCE_REUSE = 0
            raise ValueError(f'key must be {KEY_LEN} bytes')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
BLOCK_SIZE = 16
