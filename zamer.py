from time import perf_counter

from alg import nabor, sliy, vstav


def zamer():
    print("razmer,vid,sort,srednee_ms")
    for n in (100, 1000, 10000):
        for vid in ("sluch", "por", "obr", "pochti", "povt"):
            sp = nabor(n, vid, seed=42)
            for sort in (vstav, sliy):
                vrem = 0
                for i in range(5):
                    kop = sp.copy()
                    nach = perf_counter()
                    sort(kop)
                    vrem += perf_counter() - nach
                print(f"{n},{vid},{sort.__name__},{vrem * 1000 / 5:.4f}")


if __name__ == "__main__":
    zamer()
