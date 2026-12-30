THRESHOLD = 100


def filter_values_above_threshold(values):
    result = []
    for value in values:
        if value > THRESHOLD:
            result.append(value)
    return result


def main():
    data = [45, 120, 80, 150]
    print(filter_values_above_threshold(data))


if __name__ == "__main__":
    main()
