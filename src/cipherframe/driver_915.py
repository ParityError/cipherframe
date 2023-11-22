        if len(key) != KEY_LEN:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)




tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise InvalidSignature('mac mismatch')
