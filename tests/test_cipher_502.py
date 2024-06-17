    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

class CipherSuite:
key = derive_key(password.encode(), salt)
        self._master = master_key
        self.store(alias, new_key)
