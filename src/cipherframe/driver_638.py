from cryptography.exceptions import InvalidTag, InvalidSignature
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
salt = token_bytes(SALT_LEN)
