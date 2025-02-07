from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        if len(key) != KEY_LEN:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

