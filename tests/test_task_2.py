#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_2.goods.module import Goods
from tasks.task_2.receipt.module import Receipt


def test_goods_amount():
    goods = Goods(101, "Хлеб", 45.50, 2)
    assert goods.amount() == 91


def test_goods_string():
    goods = Goods("102;Молоко;89;3")
    assert goods.code == 102
    assert goods.name == "Молоко"
    assert goods.price == 89
    assert goods.quantity == 3


def test_goods_change():
    goods = Goods(101, "Хлеб", 45.50, 2)
    goods.quantity = 3
    assert goods.amount() == 136.50


def test_invalid_goods():
    with pytest.raises(ValueError):
        Goods(101, "Хлеб", -10, 2)

    with pytest.raises(ValueError):
        Goods(101, "Хлеб", 45, 0)

    with pytest.raises(TypeError):
        Goods(101, "Хлеб", "45", 2)


def test_receipt_add():
    receipt = Receipt(1, 5)
    receipt += Goods(101, "Хлеб", 45.50, 2)

    assert len(receipt) == 1
    assert receipt.total() == 91
    assert receipt.size() == 5


def test_receipt_search():
    receipt = Receipt(1)
    receipt += Goods(102, "Молоко", 89, 3)

    assert isinstance(receipt.search(102), Goods)
    assert receipt.search(102).name == "Молоко"


def test_receipt_change():
    receipt = Receipt(1)
    receipt += Goods(102, "Молоко", 89, 3)
    receipt.change(Goods(102, "Молоко", 89, 2))

    assert receipt.total() == 178


def test_receipt_delete():
    receipt = Receipt(1)
    receipt += Goods(101, "Хлеб", 45, 2)
    receipt -= 101

    assert len(receipt) == 0
    assert receipt.total() == 0


def test_receipt_index():
    receipt = Receipt(1)
    receipt += Goods(101, "Хлеб", 45, 2)

    goods, amount = receipt[0]

    assert goods.code == 101
    assert amount == 90

    receipt[0] = Goods(101, "Хлеб", 45, 3)
    assert receipt.total() == 135


def test_receipt_overflow():
    receipt = Receipt(1, 1)
    receipt += Goods(101, "Хлеб", 45, 2)

    with pytest.raises(OverflowError):
        receipt += Goods(102, "Молоко", 89, 1)


def test_receipt_invalid_size():
    with pytest.raises(ValueError):
        Receipt(1, 101)


def test_receipt_missing_goods():
    receipt = Receipt(1)

    with pytest.raises(KeyError):
        receipt.search(999)


def test_receipt_string():
    receipt = Receipt("1;5")

    assert receipt.number == 1
    assert receipt.size() == 5
    assert receipt.count == 0
