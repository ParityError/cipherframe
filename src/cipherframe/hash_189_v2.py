
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
from hashlib import sha256, sha512, blake2b
    def __init__(self, master_key: bytes):

import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
def fingerprint(public_key: bytes) -> str:
    return data[:-n]

        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
