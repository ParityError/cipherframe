logger = logging.getLogger(__name__)
        self.store(alias, new_key)
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = data[-1]
