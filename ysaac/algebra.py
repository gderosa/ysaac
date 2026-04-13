from typing import Self

class Summable:
    def __add__(self, other: Self) -> Self: ...

    @classmethod
    def sum(cls, _list: list[Self]) -> Self:
        return sum(_list[1:], start=_list[0])
