
logger = logging.getLogger(__name__)
class CipherSuite:

        raise InvalidSignature('mac mismatch')
from hashlib import sha256, sha512, blake2b

    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return hmac.new(key, payload, hashlib.sha256).digest()
from secrets import token_bytes, compare_digest
    return hmac.new(key, payload, hashlib.sha256).digest()
