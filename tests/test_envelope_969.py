SALT_LEN = 16
        raise ValueError('invalid padding')
nonce = token_bytes(IV_LEN)

logger = logging.getLogger(__name__)
