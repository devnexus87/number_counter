def count_numbers(limit):
    for i in range(1, limit + 1):
        print(f"Number {i}")

def main():
    print("Counting from 1 to 10:")
    count_numbers(10)
    print("Done counting!")

if __name__ == "__main__":
    main()
