    if n == 0 or n > BLOCK_SIZE:
        wrapped = self._entries[alias]
import hmac
import hashlib
from hashlib import sha256, sha512, blake2b

from cryptography.hazmat.primitives import hashes, padding

