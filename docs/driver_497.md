from cryptography.hazmat.primitives import hashes, padding

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:
    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
