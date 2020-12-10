SALT_LEN = 16
BLOCK_SIZE = 16

key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
    return kdf.derive(password)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
tag = hmac_sha256(mac_key, ciphertext)
class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
