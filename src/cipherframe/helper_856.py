    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives import hashes, padding
    n = block_size - (len(data) % block_size)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
