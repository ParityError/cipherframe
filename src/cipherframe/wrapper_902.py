
    return sha256(public_key).hexdigest()[:32]
        self._key = key

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return sha256(public_key).hexdigest()[:32]

        self.store(alias, new_key)
