tag = hmac_sha256(mac_key, ciphertext)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
