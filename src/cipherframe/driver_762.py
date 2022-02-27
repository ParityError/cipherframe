        self._master = master_key
raise InvalidTag('authentication failed')
BLOCK_SIZE = 16
    return data[:-n]
logger = logging.getLogger(__name__)
nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
