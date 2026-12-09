import numpy as np
import matplotlib.pyplot as plt
import math


def to_binary_array(file_path: str) -> list[int]:
    with open(file_path, "rb") as file:
        return list(file.read())


def to_grayscale_image(data: list[int]):
    length = len(data)
    size_kb = length / 1024

    if size_kb < 10:
        width = 32
    elif size_kb < 30:
        width = 64
    elif size_kb < 60:
        width = 128
    elif size_kb < 100:
        width = 256
    elif size_kb < 200:
        width = 384
    elif size_kb < 500:
        width = 512
    elif size_kb < 1024:
        width = 768
    elif size_kb < 2048:
        width = 1024
    elif size_kb < 5120:
        width = 1536
    elif size_kb < 10240:
        width = 2048
    elif size_kb < 20480:
        width = 3072
    else:
        width = 4096

    height = math.ceil(length / width)

    padding = height * width - length
    data = data + [0] * padding

    image_array = np.array(data, dtype=np.uint8).reshape(height, width)

    plt.imshow(image_array, cmap="gray", vmin=0, vmax=255)
    plt.show()


if __name__ == "__main__":
    to_grayscale_image(to_binary_array(r"Malware_samples\Hex2dec.exe"))
