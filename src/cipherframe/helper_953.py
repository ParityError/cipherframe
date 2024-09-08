logger = logging.getLogger(__name__)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)

key = derive_key(password.encode(), salt)


        return decrypt(self._key, blob, aad)
