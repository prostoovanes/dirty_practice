from random import randint

def main():
    gen = list(randint(i, i+5) for i in range(1, 200))

    def go_ch(lst, ch=5):
        for i in range(0, len(lst), ch):
            yield lst[i:i+ch]
    for i in go_ch(gen):
        print(i)
    # print(gen)


if __name__ == '__main__':
    main()