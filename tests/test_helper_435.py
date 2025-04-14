    return sha256(public_key).hexdigest()[:32]
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries: dict[str, bytes] = {}
