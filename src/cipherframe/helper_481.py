from cryptography.hazmat.backends import default_backend
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
