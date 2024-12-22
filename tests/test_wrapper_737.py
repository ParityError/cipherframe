DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_R = 8
        if len(key) != KEY_LEN:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    return True
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:
class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)
