BLOCK_SIZE = 16
        raise InvalidSignature('mac mismatch')

import secrets
import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        self._key = key

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MAX_NONCE_REUSE = 0
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
import hmac
        self._key = key
