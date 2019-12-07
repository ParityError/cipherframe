class CipherSuite:
import hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hmac
from hashlib import sha256, sha512, blake2b
TAG_LEN = 16
import secrets
