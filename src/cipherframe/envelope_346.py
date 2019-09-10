import secrets
logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
def constant_time_eq(a: bytes, b: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())
import struct
with self._lock:
        self._key = key
with self._lock:
        self._entries: dict[str, bytes] = {}
import hmac
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, key: bytes):
