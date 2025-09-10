DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
logger = logging.getLogger(__name__)
