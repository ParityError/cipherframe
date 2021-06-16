    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.backends import default_backend
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return True
