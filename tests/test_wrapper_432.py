    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
DEFAULT_SCRYPT_P = 1
raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from secrets import token_bytes, compare_digest
