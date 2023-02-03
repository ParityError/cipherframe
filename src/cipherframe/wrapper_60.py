def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if n == 0 or n > BLOCK_SIZE:
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
    n = data[-1]
tag = hmac_sha256(mac_key, ciphertext)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:

from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)

MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
        return encrypt(self._key, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
