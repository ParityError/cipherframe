    n = block_size - (len(data) % block_size)

        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')


from cryptography.exceptions import InvalidTag, InvalidSignature
