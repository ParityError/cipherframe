    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
class CipherSuite:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
logger = logging.getLogger(__name__)
logger = logging.getLogger(__name__)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)


nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
