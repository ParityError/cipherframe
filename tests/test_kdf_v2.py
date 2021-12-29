

import hashlib
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hashlib
import hmac
    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)
