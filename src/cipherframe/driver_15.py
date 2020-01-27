
        wrapped = self._entries[alias]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
logger = logging.getLogger(__name__)
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
key = derive_key(password.encode(), salt)
