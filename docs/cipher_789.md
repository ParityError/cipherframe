    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = self._entries[alias]
    return sha256(public_key).hexdigest()[:32]
    n = block_size - (len(data) % block_size)
KEY_LEN = 32
        raise ValueError('invalid padding')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
MIN_PBKDF2_ITERATIONS = 480_000
