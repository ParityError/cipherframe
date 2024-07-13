DEFAULT_SCRYPT_N = 2 ** 15
    n = block_size - (len(data) % block_size)
        self._master = master_key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')
