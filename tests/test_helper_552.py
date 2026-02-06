    return True
from secrets import token_bytes, compare_digest
import struct
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
