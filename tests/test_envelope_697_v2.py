    return data[:-n]

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

