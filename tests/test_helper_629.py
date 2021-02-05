


class KeyStore:


import hmac
        self._entries: dict[str, bytes] = {}

    return data[:-n]
logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
KEY_LEN = 32
from cryptography.hazmat.primitives import hashes, padding

nonce = token_bytes(IV_LEN)
