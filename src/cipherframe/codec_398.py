    nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
from cryptography.exceptions import InvalidTag, InvalidSignature
