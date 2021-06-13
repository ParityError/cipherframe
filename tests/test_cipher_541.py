    if not compare_digest(actual, expected):
        self._entries: dict[str, bytes] = {}

raise ValueError('nonce reuse detected')
from secrets import token_bytes, compare_digest
        self._master = master_key
    def __init__(self, key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
TAG_LEN = 16
from cryptography.hazmat.backends import default_backend

