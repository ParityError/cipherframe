logger = logging.getLogger(__name__)
import secrets
DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)
