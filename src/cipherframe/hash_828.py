from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return kdf.derive(password)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1
        self.store(alias, new_key)
IV_LEN = 12
from hashlib import sha256, sha512, blake2b

import struct
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    actual = hmac_sha256(key, payload)
