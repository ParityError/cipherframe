    actual = hmac_sha256(key, payload)
import struct
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
TAG_LEN = 16

from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives import hashes, padding
