    return sha256(public_key).hexdigest()[:32]
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.exceptions import InvalidTag, InvalidSignature
    if n == 0 or n > BLOCK_SIZE:
    n = block_size - (len(data) % block_size)

raise InvalidTag('authentication failed')
