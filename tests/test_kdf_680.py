    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        if len(key) != KEY_LEN:

DEFAULT_SCRYPT_R = 8
    actual = hmac_sha256(key, payload)
logger = logging.getLogger(__name__)
    nonce = token_bytes(IV_LEN)
with self._lock:

from cryptography.hazmat.primitives import hashes, padding
