#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math


class Goods:
    def __init__(self, code, name=None, price=None, quantity=None):
        if isinstance(code, str) and name is None:
            code, name, price, quantity = code.split(";")
            code = int(code)
            price = float(price)
            quantity = int(quantity)

        self.code = code
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def code(self):
        return self._code

    @code.setter
    def code(self, value):
        if type(value) is not int:
            raise TypeError("Код должен быть целым числом")
        if value <= 0:
            raise ValueError("Код должен быть положительным")
        self._code = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Название должно быть строкой")
        if not value.strip():
            raise ValueError("Название не должно быть пустым")
        self._name = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if type(value) not in (int, float):
            raise TypeError("Цена должна быть числом")
        if not math.isfinite(value) or value < 0:
            raise ValueError("Некорректная цена")
        self._price = float(value)

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if type(value) is not int:
            raise TypeError("Количество должно быть целым числом")
        if value <= 0:
            raise ValueError("Количество должно быть положительным")
        self._quantity = value

    def amount(self):
        return round(self.price * self.quantity, 2)

    def __str__(self):
        return (
            f"{self.code} | {self.name} | "
            f"{self.price:.2f} руб. x {self.quantity} = "
            f"{self.amount():.2f} руб."
        )
