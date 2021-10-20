from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
        return encrypt(self._key, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
