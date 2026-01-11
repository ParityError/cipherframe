    if n == 0 or n > BLOCK_SIZE:
raise ValueError('nonce reuse detected')
    def __init__(self, master_key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:

    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)

