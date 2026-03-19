    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
