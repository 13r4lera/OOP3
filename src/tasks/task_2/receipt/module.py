#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from copy import copy
from datetime import datetime

from tasks.task_2.goods.module import Goods


class Receipt:
    MAX_SIZE = 100

    def __init__(self, number, size=10):
        if isinstance(number, str):
            number, size = map(int, number.split(";"))

        if type(number) is not int or type(size) is not int:
            raise TypeError("Номер и размер должны быть целыми числами")

        if number <= 0:
            raise ValueError("Некорректный номер чека")

        if not 1 <= size <= self.MAX_SIZE:
            raise ValueError("Некорректный размер чека")

        self.number = number
        self.date = datetime.now()
        self._size = size
        self.count = 0
        self._items = []

    def size(self):
        return self._size

    def _find_index(self, code):
        for index, (goods, amount) in enumerate(self._items):
            if goods.code == code:
                return index
        raise KeyError(f"Товар с кодом {code} не найден")

    def add(self, goods):
        if not isinstance(goods, Goods):
            raise TypeError("Ожидается объект Goods")

        if self.count >= self._size:
            raise OverflowError("Чек заполнен")

        if any(item.code == goods.code for item, _ in self._items):
            raise ValueError("Товар с таким кодом уже существует")

        self._items.append((copy(goods), goods.amount()))
        self.count += 1

    def change(self, goods):
        if not isinstance(goods, Goods):
            raise TypeError("Ожидается объект Goods")

        index = self._find_index(goods.code)
        self[index] = goods

    def delete(self, code):
        index = self._find_index(code)
        del self._items[index]
        self.count -= 1

    def search(self, code):
        index = self._find_index(code)
        return copy(self._items[index][0])

    def total(self):
        return round(sum(amount for _, amount in self._items), 2)

    def __getitem__(self, index):
        goods, amount = self._items[index]
        return copy(goods), amount

    def __setitem__(self, index, goods):
        if not isinstance(goods, Goods):
            raise TypeError("Ожидается объект Goods")

        old_goods, _ = self._items[index]

        if goods.code != old_goods.code and any(
            item.code == goods.code for item, _ in self._items
        ):
            raise ValueError("Товар с таким кодом уже существует")

        self._items[index] = (copy(goods), goods.amount())

    def __len__(self):
        return self.count

    def __iadd__(self, goods):
        self.add(goods)
        return self

    def __isub__(self, code):
        self.delete(code)
        return self

    def __str__(self):
        lines = [
            f"Товарный чек № {self.number}",
            self.date.strftime("%d.%m.%Y %H:%M:%S"),
            "-" * 50,
        ]

        for goods, _ in self._items:
            lines.append(str(goods))

        lines.extend(
            [
                "-" * 50,
                f"Количество позиций: {len(self)}",
                f"Вместимость чека: {self.size()}",
                f"Итого: {self.total():.2f} руб.",
            ]
        )

        return "\n".join(lines)
