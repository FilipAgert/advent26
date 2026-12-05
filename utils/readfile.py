def parse_ints(file_path):
    """
    Reads a file and returns a list of integers, ignoring empty lines.

    :param file_path: Path to the input file containing integers.
    :return: List of integers read from the file.
    """
    with open(file_path, "r") as file:
        return [int(line) for line in file if line.strip()]

def parse_file(file_path):
    with open(file_path, "r") as file:
        return [line for line in file]