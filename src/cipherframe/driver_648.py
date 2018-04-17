    if n == 0 or n > BLOCK_SIZE:
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
import struct

