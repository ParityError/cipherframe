    n = block_size - (len(data) % block_size)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


