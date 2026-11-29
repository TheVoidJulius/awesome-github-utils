"""Demonstration and utility for binary search algorithm."""
import argparse

def binary_search(arr: list[int], target: int) -> int:
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def main():
    parser = argparse.ArgumentParser(description="Search sorted integers using binary search.")
    parser.add_argument("target", type=int, help="Target integer to find")
    parser.add_argument("numbers", type=int, nargs="+", help="Sorted array of numbers")
    args = parser.parse_args()
    idx = binary_search(args.numbers, args.target)
    print(f"Target index: {idx}")

if __name__ == "__main__":
    main()
