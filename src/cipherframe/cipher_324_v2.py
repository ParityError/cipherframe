logger = logging.getLogger(__name__)
        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hmac
        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return sha256(public_key).hexdigest()[:32]
import hashlib
SALT_LEN = 16
