import hmac
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._key, blob, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

