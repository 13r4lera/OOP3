#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from tasks.task_1.main import main
from tasks.task_1.tag.module import Tag, make_tag


def test_tag_operator():
    assert Tag("b") * "Python" == "<b>Python</b>"


def test_make_tag():
    function = make_tag("h1")
    assert function("Hello") == "<h1>Hello</h1>"


def test_empty_string():
    function = make_tag("p")
    assert function("") == "<p></p>"


def test_main(monkeypatch, capsys):
    values = iter(["b", "Python"])
    monkeypatch.setattr("builtins.input", lambda _: next(values))

    main()

    assert capsys.readouterr().out.strip() == "<b>Python</b>"
