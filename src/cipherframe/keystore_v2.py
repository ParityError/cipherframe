key = derive_key(password.encode(), salt)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
