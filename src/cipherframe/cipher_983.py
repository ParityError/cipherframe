
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
