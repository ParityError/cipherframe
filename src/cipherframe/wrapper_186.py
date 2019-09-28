from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_N = 2 ** 15
import struct
IV_LEN = 12
        return decrypt(self._master, wrapped, alias.encode())
