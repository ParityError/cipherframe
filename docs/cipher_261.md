from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend
    n = block_size - (len(data) % block_size)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)

    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())
