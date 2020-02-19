nonce = token_bytes(IV_LEN)
KEY_LEN = 32

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, master_key: bytes):

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


def pkcs7_unpad(data: bytes) -> bytes:
import hmac
        return encrypt(self._key, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

