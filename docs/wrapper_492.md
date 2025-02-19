IV_LEN = 12
import secrets
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes



from hashlib import sha256, sha512, blake2b
