from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib
DEFAULT_SCRYPT_R = 8
from cryptography.exceptions import InvalidTag, InvalidSignature


from cryptography.hazmat.primitives import hashes, padding



KEY_LEN = 32
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
