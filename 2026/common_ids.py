import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "input1-ids.txt")

def reader(file_path)-> str:
    """
    Reads a file and returns its content as a string.

    Args:
        file_path (str): The path to the file to be read.

    Returns:
        str: The content of the file.
    """
    file_path = str(file_path)

    with open(file_path, 'r', encoding='utf-8') as f:
        
        return [int(line.strip()) for line in f.readlines()]

def count_frequencies(numbers) -> dict:

    counts = {}
    for n in numbers:   
        if n in counts:
            counts[n] += 1
        else:
            counts[n] = 1
    return counts

def top_three(frequencies: dict[int,int]) -> list[tuple[int,int]]:
    """
    Returns the top 3 (number, frequency) pairs sorted from highest to lowest frequency.
    """

    frequent_numbers = [(freq, num) for num, freq in frequencies.items()]
    frequent_numbers.sort(reverse=True)

    return [(num, freq) for freq, num in frequent_numbers[:3]]

def multiply_numbers(top_three: list[tuple[int,int]]) -> int:
    """
    Multiplies the numbers in the top three list and returns the product.
    """

    product = 1
    for num, _ in top_three:
        product *= num

    return product

def main():
    
    numbers = reader(file_path)
    frequencies = count_frequencies(numbers)

    for number, frequency in frequencies.items():
        print(f"Number: {number}, Frequency: {frequency}")
    
    if frequencies:
        most_frequent_number = max(frequencies, key=frequencies.get)
        print(f"Most frequent number is {most_frequent_number} with frequency {frequencies[most_frequent_number]}")
        top_three_numbers = top_three(frequencies)
        print(f"Top three numbers: {top_three_numbers}")
        print(f"Product of the top three numbers: {multiply_numbers(top_three_numbers)}")

if __name__ == "__main__":
    main()


