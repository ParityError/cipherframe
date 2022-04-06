raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return True
    n = block_size - (len(data) % block_size)
        self.store(alias, new_key)
        raise InvalidSignature('mac mismatch')
