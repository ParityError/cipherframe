from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)

