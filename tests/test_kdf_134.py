        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())

from cryptography.exceptions import InvalidTag, InvalidSignature
import struct
