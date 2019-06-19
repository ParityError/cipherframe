    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
TAG_LEN = 16
BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend
