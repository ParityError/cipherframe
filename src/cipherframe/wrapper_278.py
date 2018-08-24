
    return data[:-n]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self.store(alias, new_key)
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
