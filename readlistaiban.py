#!/usr/bin/env python
#-*- coding: utf-8 -*-

""" Simplest reader of listaiban.xls
"""

import re
import datetime
import xlibre


def main():
    """ Main script """
    do_output("tables-pt/agencias.tsv")


def do_output(outname):
    """ Output to tables-pt/agencias.tsv """
    seq, annot, _ = reader()
    astr = ""
    for yline, item in enumerate(seq, 1):
        astr += '\t'.join(smart(item)) + '\n'
    with open(outname, "wb") as fdout:
        fdout.write(astr.encode("utf-8"))
    best_date = annot.get("@DATE", (None, "-"))
    a_date = best_date[1].split(",")[-1].strip().split(" ")[0].strip()
    print(f"Written TSV to: {outname}; date: {a_date}", end="\n\n")
    print(annot)


def reader(path: str = ""):
    """ Reads old Excel format and gathers list in sequence """
    annot, line = {}, []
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
    annot["@DATE"] = (cont[-1], seq[-1][0])
    lst, dct = [], {}
    for items in seq:
        astr = ''.join(items).strip()
        if not astr:
            continue
        if astr.startswith("(1)"):
            break
        if "The same IBAN Bank Identifier may be used by different" in astr:
            break
        key = items[1]
        if key in dct:
            print(f"Warning: Duplicate key: {[key]}")
            dct[key].append(items)
        elif key:
            dct[key] = [items]
        lst.append(items)
    return lst, annot, dct


def smart(field):
    """ May be a date,
		see: xlrd xldate_as_datetime()
    """
    if isinstance(field, datetime.datetime):
        return f'("Date", {field})'
    return field


def limpar(astr: str, annot: dict, idx):
    """ Ignora parentesis. """
    assert isinstance(astr, str), f"Failed, column {idx}"
    match = re.match(r"^([^(]+?)(\([^)]*\))?$", astr)
    if not match:
        if ";" in astr.strip(";"):
            rest = astr.split(";")[-1]
            if rest:
                return rest
        return astr
    grp2 = match.group(2)
    if grp2 is not None:
        assert astr not in annot, f"Duplicate: {astr}, for {[grp2]}"
        annot[astr] = (idx, grp2)
    astr = match.group(1)
    return astr


if __name__ == "__main__":
    main()
