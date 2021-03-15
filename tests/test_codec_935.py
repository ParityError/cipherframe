        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return kdf.derive(password)
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, master_key: bytes):
        self._master = master_key
