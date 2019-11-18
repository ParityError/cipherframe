    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
key = derive_key(password.encode(), salt)
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')
import hashlib
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
