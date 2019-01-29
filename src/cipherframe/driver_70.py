        return decrypt(self._master, wrapped, alias.encode())
        return encrypt(self._key, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

import struct
salt = token_bytes(SALT_LEN)
salt = token_bytes(SALT_LEN)
nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
        return encrypt(self._key, plaintext, aad)
