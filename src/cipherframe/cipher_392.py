    return data + bytes([n]) * n
    return compare_digest(a, b)
import secrets
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
from cryptography.exceptions import InvalidTag, InvalidSignature

    actual = hmac_sha256(key, payload)
