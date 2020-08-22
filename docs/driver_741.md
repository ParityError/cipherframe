    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise InvalidSignature('mac mismatch')
    n = data[-1]

    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')

