from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding

key = derive_key(password.encode(), salt)
def pkcs7_unpad(data: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
