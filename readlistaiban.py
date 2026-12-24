#!/usr/bin/env python
#-*- coding: utf-8 -*-

""" Simplest reader of listaiban.xls
"""

import re
import datetime
import xlibre


def main():
    seq, _ = reader()
    for yline, item in enumerate(seq, 1):
        if yline <= 1:
            continue
        astr = '\t'.join(smart(item))
        print(astr)


def reader(path: str = ""):
    """ Reads old Excel format and gathers list in sequence """
    annot = {}
    wbk = xlibre.ABook("BdP")
    isok = wbk.load(path if path else "docs/listaiban.xls")
    assert isok is True, "reader()"
    cont = wbk.ibook.current.lines()
    seq = [
        [
            limpar(
                ';'.join(
                    aba.strip().split("\n"),
                ),
                annot,
                idx,
            ) if isinstance(aba, str) else smart(aba)
            for idx, aba in enumerate(line, 1)
        ]
        for line in cont
        if len(line) == 4
    ]
    return seq, annot


def smart(field):
    """ May be a date,
		see: xlrd xldate_as_datetime()
    """
    if isinstance(field, datetime.datetime):
        return f'["Date:", {field}]'
    return field


def limpar(astr: str, annot: dict, idx):
    """ Ignora parentesis. """
    assert isinstance(astr, str), f"Failed, column {idx}"
    match = re.match(r"^([^(]+?)(\([^)]*\))?$", astr)
    if not match:
        return astr
    grp2 = match.group(2)
    if grp2 is not None:
        assert astr not in annot, f"Duplicate: {astr}, for {[grp2]}"
        annot[astr] = (idx, grp2)
    return match.group(1)


if __name__ == "__main__":
    main()
