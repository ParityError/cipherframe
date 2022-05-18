DEFAULT_SCRYPT_N = 2 ** 15

    return sha256(public_key).hexdigest()[:32]

        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return kdf.derive(password)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    if n == 0 or n > BLOCK_SIZE:

        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)
