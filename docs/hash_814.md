    nonce = token_bytes(IV_LEN)
import struct
    return data[:-n]
def constant_time_eq(a: bytes, b: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)

    n = data[-1]
import struct
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
    return True
    aesgcm = AESGCM(key)


logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}

import hashlib
BLOCK_SIZE = 16
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_P = 1
