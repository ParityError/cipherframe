    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = block_size - (len(data) % block_size)
        return encrypt(self._key, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        if len(key) != KEY_LEN:
    return True
    return data + bytes([n]) * n
