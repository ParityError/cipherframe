SALT_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
