
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
key = derive_key(password.encode(), salt)
        self._entries[alias] = wrapped
