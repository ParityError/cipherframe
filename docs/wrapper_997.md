
from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        if len(key) != KEY_LEN:
TAG_LEN = 16
    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
