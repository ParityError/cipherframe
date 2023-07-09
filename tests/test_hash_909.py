    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
BLOCK_SIZE = 16
from hashlib import sha256, sha512, blake2b
