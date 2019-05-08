tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:

TAG_LEN = 16
        wrapped = self._entries[alias]
IV_LEN = 12
    return data[:-n]
        self._master = master_key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import struct
import hashlib
from cryptography.hazmat.primitives import hashes, padding
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
