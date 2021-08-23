    return data[:-n]
from hashlib import sha256, sha512, blake2b



    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
