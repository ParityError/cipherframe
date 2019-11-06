key = derive_key(password.encode(), salt)


from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives import hashes, padding
TAG_LEN = 16
        self._key = key
        self._entries: dict[str, bytes] = {}
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
