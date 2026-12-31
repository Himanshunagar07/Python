import sys

def count_lines(filename):
    with open(filename) as f:
        return len(f.readlines())


if __name__ == "__main__":
    filename = sys.argv[1]
    num_line = count_lines(filename)
    print(f"Number of lines in {filename}: {num_line}")