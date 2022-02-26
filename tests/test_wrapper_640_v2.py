    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)

import struct
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)
salt = token_bytes(SALT_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
logger = logging.getLogger(__name__)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)

