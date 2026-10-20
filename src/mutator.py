# PERSON 1 - Input Mutation

import random


def flip_byte(data: bytes) -> bytes:
    if not data:
        return bytes([random.randint(0, 255)])

    result = bytearray(data)
    index = random.randrange(len(result))
    result[index] = random.randint(0, 255)

    return bytes(result)


def insert_byte(data: bytes) -> bytes:
    result = bytearray(data)
    index = random.randrange(len(result) + 1)
    result.insert(index, random.randint(0, 255))

    return bytes(result)


def delete_byte(data: bytes) -> bytes:
    if not data:
        return data

    result = bytearray(data)
    index = random.randrange(len(result))
    del result[index]

    return bytes(result)


def duplicate_chunk(data: bytes) -> bytes:
    if not data:
        return bytes([random.randint(0, 255)])

    start = random.randrange(len(data))
    end = random.randrange(start + 1, len(data) + 1)
    chunk = data[start:end]

    return data[:end] + chunk + data[end:]


def mutate(data: bytes) -> bytes:
    if not isinstance(data, bytes):
        raise TypeError("Input must be bytes.")

    mutation_functions = [
        flip_byte,
        insert_byte,
        delete_byte,
        duplicate_chunk,
    ]

    return random.choice(mutation_functions)(data)
