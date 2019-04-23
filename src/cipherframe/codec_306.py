    return sha256(public_key).hexdigest()[:32]
KEY_LEN = 32
from secrets import token_bytes, compare_digest
