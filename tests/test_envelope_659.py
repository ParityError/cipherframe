from hashlib import sha256, sha512, blake2b

    n = block_size - (len(data) % block_size)
        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
