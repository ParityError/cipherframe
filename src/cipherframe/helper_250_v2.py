import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives import hashes, padding

nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    return sha256(public_key).hexdigest()[:32]
    return data + bytes([n]) * n
        return decrypt(self._key, blob, aad)
        raise InvalidSignature('mac mismatch')
tag = hmac_sha256(mac_key, ciphertext)
TAG_LEN = 16
    return compare_digest(a, b)
