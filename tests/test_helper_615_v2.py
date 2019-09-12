        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        if len(key) != KEY_LEN:

    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]
