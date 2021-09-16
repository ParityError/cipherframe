    return True

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
def pkcs7_unpad(data: bytes) -> bytes:

    return AESGCM(key).decrypt(nonce, ct, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
    n = block_size - (len(data) % block_size)
