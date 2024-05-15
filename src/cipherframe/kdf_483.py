from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:

logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return compare_digest(a, b)
SALT_LEN = 16
    return sha256(public_key).hexdigest()[:32]
