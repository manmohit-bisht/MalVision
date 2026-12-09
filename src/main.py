import numpy as np
import matplotlib.pyplot as plt
import math


def to_binary_array(file_path: str) -> list[int]:
    with open(file_path, "rb") as file:
        return list(file.read())


def to_grayscale_image(data: list[int]):
    length = len(data)
    width = 512
    height = math.ceil(length / width)

    padding = height * width - length
    data = data + [0] * padding
    image_array = np.array(data, dtype=np.uint8).reshape(height, width)
    plt.imshow(image_array, cmap="gray", vmin=0, vmax=255)
    plt.show()


if __name__ == "__main__":
    print(to_binary_array(r"Malware_samples\Hex2dec.exe"))
    to_grayscale_image(to_binary_array(r"Malware_samples\Hex2dec.exe"))
