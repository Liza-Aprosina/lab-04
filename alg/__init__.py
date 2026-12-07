from random import Random


def prover(a, b):
    if type(a) != int or type(b) != int:
        raise TypeError("Нужны целые числа")


def nod(a, b):
    prover(a, b)
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def nod_rek(a, b):
    prover(a, b)
    if b == 0:
        return abs(a)
    return nod_rek(b, a % b)


def vstav(sp):
    if not isinstance(sp, list):
        raise TypeError("Нужен список")
    sp = sp.copy()
    for i in range(1, len(sp)):
        chis = sp[i]
        j = i
        while j > 0 and chis < sp[j - 1]:
            sp[j] = sp[j - 1]
            j -= 1
        sp[j] = chis
    return sp


def sliy(sp):
    if not isinstance(sp, list):
        raise TypeError("Нужен список")
    ser = len(sp) // 2
    if ser == 0:
        return sp.copy()
    lev = sliy(sp[:ser])
    prav = sliy(sp[ser:])
    itog = []
    i = j = 0
    while i < len(lev) and j < len(prav):
        if prav[j] < lev[i]:
            itog.append(prav[j])
            j += 1
        else:
            itog.append(lev[i])
            i += 1
    itog.extend(lev[i:])
    itog.extend(prav[j:])
    return itog


class Stek:
    def __init__(self):
        self._sp = []

    def dob(self, zn):
        self._sp.append(zn)

    def snyat(self):
        return self._sp.pop()

    def verh(self):
        return self._sp[-1]

    def __len__(self):
        return len(self._sp)


def nabor(n, vid, seed=None):
    if n < 0:
        raise ValueError("Размер должен быть неотрицательным")
    sl = Random(seed)
    if vid == "sluch":
        return [sl.randint(-n, n) for i in range(n)]
    if vid == "povt":
        return [sl.randint(0, 3) for i in range(n)]
    if vid == "obr":
        return list(range(n - 1, -1, -1))
    sp = list(range(n))
    if vid == "por":
        return sp
    if vid == "pochti":
        if n > 1:
            for i in range(max(1, n // 100)):
                j = sl.randrange(n - 1)
                sp[j], sp[j + 1] = sp[j + 1], sp[j]
        return sp
    raise ValueError("Неизвестный вид набора")
