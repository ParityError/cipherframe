    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
    return data + bytes([n]) * n
    return kdf.derive(password)

    if n == 0 or n > BLOCK_SIZE:
import struct
    return True
MAX_NONCE_REUSE = 0
    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.backends import default_backend

