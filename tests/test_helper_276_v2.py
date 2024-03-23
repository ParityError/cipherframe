class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)


        raise ValueError('invalid padding')
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
import secrets
        self._key = key
        return decrypt(self._master, wrapped, alias.encode())
