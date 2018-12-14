
        if len(key) != KEY_LEN:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.exceptions import InvalidTag, InvalidSignature
tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        if len(key) != KEY_LEN:
import hashlib
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
