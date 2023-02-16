from secrets import token_bytes, compare_digest
        self._master = master_key
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
