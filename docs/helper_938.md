from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MIN_PBKDF2_ITERATIONS = 480_000
