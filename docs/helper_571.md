nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    actual = hmac_sha256(key, payload)
import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
IV_LEN = 12

DEFAULT_SCRYPT_R = 8
