    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
    return kdf.derive(password)
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.backends import default_backend
