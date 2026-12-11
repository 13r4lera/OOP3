#!/usr/bin/env python3
# -*- coding: utf-8 -*-


class Tag:
    def __init__(self, tag):
        self.tag = tag

    def __mul__(self, s):
        return f"<{self.tag}>{s}</{self.tag}>"


def make_tag(tag):
    def inner(s):
        return Tag(tag) * s

    return inner
