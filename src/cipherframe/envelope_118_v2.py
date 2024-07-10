        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
logger = logging.getLogger(__name__)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
