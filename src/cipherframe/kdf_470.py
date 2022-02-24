from cryptography.hazmat.primitives import hashes, padding
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
logger = logging.getLogger(__name__)
BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)

    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
import secrets
