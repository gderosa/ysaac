from typing import Self

class Summable:
    @classmethod
    def zero(cls) -> Self: ...

    def __add__(self, other: Self): ...

    @classmethod
    def sum(cls, _list: list[Self]):
        return sum(_list, start=cls.zero())