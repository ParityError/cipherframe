    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]

    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._master = master_key
        raise ValueError('invalid padding')
BLOCK_SIZE = 16
