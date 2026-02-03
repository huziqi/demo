# stats.py - Version 1: Basic number counter

def count_numbers(numbers):
    """Count how many numbers are in the list"""
    count = 0
    for number in numbers:
        count = count + 1
    return count

def main():
    numbers = [1, 2, 3, 4, 5]
    result = count_numbers(numbers)
    print(f"There are {result} numbers in the list")

if __name__ == "__main__":
    main()