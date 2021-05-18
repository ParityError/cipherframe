        return decrypt(self._master, wrapped, alias.encode())

    n = block_size - (len(data) % block_size)
        raise InvalidSignature('mac mismatch')
raise InvalidTag('authentication failed')
import secrets

logger = logging.getLogger(__name__)

    def __init__(self, key: bytes):
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1


