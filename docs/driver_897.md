
    actual = hmac_sha256(key, payload)
    n = data[-1]
    aesgcm = AESGCM(key)
        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        if len(key) != KEY_LEN:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    nonce = token_bytes(IV_LEN)

salt = token_bytes(SALT_LEN)

