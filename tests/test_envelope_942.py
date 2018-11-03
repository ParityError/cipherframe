    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return True
salt = token_bytes(SALT_LEN)



    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
