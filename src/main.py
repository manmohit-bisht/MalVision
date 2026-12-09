import numpy as np
import matplotlib.pyplot as plt


def to_binary_array(file_path: str) -> list[int]:
    with open(file_path, "rb") as file:
        return list(file.read())


def to_grayscale_image(data: list[int]):
    matrix = np.array(data, dtype=np.uint8).reshape(2, 3)
    plt.imshow(matrix, cmap="gray", vmin=0, vmax=255)
    plt.show()


if __name__ == "__main__":
    print(to_binary_array(r"src\test.txt"))
    to_grayscale_image([0, 50, 100, 150, 200, 255])
