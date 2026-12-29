def do_it(values):
    result = []
    for value in values:
        if value > 100:
            result.append(value)
    return result


def main():
    data = [45, 120, 80, 150]
    print(do_it(data))


if __name__ == "__main__":
    main()
