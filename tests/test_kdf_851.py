
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
logger = logging.getLogger(__name__)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
