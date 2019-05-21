    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return compare_digest(a, b)
    n = block_size - (len(data) % block_size)

    return sha256(public_key).hexdigest()[:32]

    return kdf.derive(password)
        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
