    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_N = 2 ** 15
            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)
