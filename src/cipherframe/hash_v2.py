    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import secrets
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
