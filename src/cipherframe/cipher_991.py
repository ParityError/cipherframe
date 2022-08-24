    return data + bytes([n]) * n
        raise InvalidSignature('mac mismatch')
IV_LEN = 12
        self._master = master_key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
key = derive_key(password.encode(), salt)
