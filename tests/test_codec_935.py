logger = logging.getLogger(__name__)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature

raise InvalidTag('authentication failed')

import struct

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        wrapped = self._entries[alias]

def fingerprint(public_key: bytes) -> str:
SALT_LEN = 16
