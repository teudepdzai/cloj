#!/usr/bin/env python3
# -*- coding: utf-8 -*-
PROBLEMS = [
    {
        "slug": "npbp",
        "title": "Đổi từ hệ đếm nhị phân sang hệ đếm bát phân",
        "desc": (
            "Cho xâu `S` tối đa 200 kí tự biểu diễn một số trong hệ đếm nhị phân "
            "(chỉ gồm các kí tự `0` và `1`). Hãy đổi `S` từ hệ đếm nhị phân sang hệ đếm cơ số 8."
        ),
        "inp": "Tệp văn bản **NPBP.INP** gồm một dòng duy nhất chứa xâu `S`.",
        "out": "Ghi ra tệp văn bản **NPBP.OUT** một dòng duy nhất chứa số trong hệ đếm cơ số 8 đã đổi được.",
        "samples": [("1010101111", "1257")],
        "infile": "NPBP.INP",
        "outfile": "NPBP.OUT",
    },
    {
        "slug": "msnp",
        "title": "Đổi từ hệ đếm thập lục phân sang hệ đếm nhị phân",
        "desc": (
            "Cho xâu `S` tối đa 50 kí tự biểu diễn một số trong hệ đếm cơ số 16 "
            "(gồm các chữ số `0-9` và các chữ cái `A-F`). Hãy đổi `S` từ hệ đếm cơ số 16 "
            "sang hệ đếm nhị phân."
        ),
        "inp": "Tệp văn bản **MSNP.INP** gồm một dòng duy nhất chứa xâu `S`.",
        "out": "Ghi ra tệp văn bản **MSNP.OUT** một dòng duy nhất chứa số trong hệ đếm nhị phân đã đổi được.",
        "samples": [("2A", "101010")],
        "infile": "MSNP.INP",
        "outfile": "MSNP.OUT",
    },
    {
        "slug": "demxau",
        "title": "Đếm xâu trong xâu",
        "desc": (
            "Cho hai xâu `S1` và `S2` tối đa 255 kí tự chữ cái. Hãy đếm số lần `S1` xuất hiện "
            "trong `S2` và chỉ ra các vị trí nếu có.\n\n"
            "Các vị trí được đánh số từ 1. Hai lần xuất hiện được tính riêng nếu chúng bắt đầu "
            "ở hai vị trí khác nhau, kể cả khi chúng chồng lấn lên nhau."
        ),
        "inp": (
            "Tệp văn bản **DEMXAU.INP** gồm hai dòng:\n\n"
            "- Dòng thứ nhất chứa xâu `S1`;\n"
            "- Dòng thứ hai chứa xâu `S2`."
        ),
        "out": (
            "Ghi ra tệp văn bản **DEMXAU.OUT**:\n\n"
            "- Nếu có `S1` xuất hiện trong `S2`: dòng thứ nhất chứa số lần `S1` có trong `S2`; "
            "dòng thứ hai chứa các vị trí bắt đầu của `S1` trong `S2` theo thứ tự tăng dần, "
            "cách nhau bởi dấu cách.\n"
            "- Nếu không có `S1` trong `S2`: ghi một dòng duy nhất chứa số `0`."
        ),
        "samples": [("abc\nabcdabc", "2\n1 5")],
        "infile": "DEMXAU.INP",
        "outfile": "DEMXAU.OUT",
    },
    {
        "slug": "xaughep",
        "title": "Tìm xâu ghép dài nhất",
        "desc": (
            "Cho xâu `S` tối đa 255 ký tự gồm các chữ cái, chữ số và dấu cách. Hãy kiểm tra "
            "xem `S` có phải là ghép của một số lần (ít nhất hai lần) một xâu `X` nào đó không. "
            "Nếu có, hãy đưa ra xâu `X` dài nhất có thể; nếu không, ghi số `0`."
        ),
        "inp": "Tệp văn bản **XAUGHEP.INP** gồm một dòng duy nhất chứa xâu `S`.",
        "out": (
            "Ghi ra tệp văn bản **XAUGHEP.OUT** một dòng duy nhất chứa xâu `X` dài nhất ghép "
            "thành `S`, hoặc ghi số `0` nếu không có xâu `X` như vậy."
        ),
        "samples": [("abcabcabc", "abc")],
        "infile": "XAUGHEP.INP",
        "outfile": "XAUGHEP.OUT",
    },
    {
        "slug": "npms",
        "title": "Đổi từ hệ đếm nhị phân sang hệ đếm thập lục phân",
        "desc": (
            "Cho xâu `S` độ dài tối đa 200 kí tự biểu diễn một số trong hệ đếm nhị phân "
            "(chỉ gồm các kí tự `0` và `1`). Hãy đổi `S` từ hệ đếm nhị phân sang hệ đếm cơ số 16 "
            "(dùng các chữ số `0-9` và các chữ cái in hoa `A-F`)."
        ),
        "inp": "Tệp văn bản **NPMS.INP** gồm một dòng duy nhất chứa xâu `S`.",
        "out": "Ghi ra tệp văn bản **NPMS.OUT** một dòng duy nhất chứa số trong hệ đếm cơ số 16 đã đổi được.",
        "samples": [("110101100", "1AC")],
        "infile": "NPMS.INP",
        "outfile": "NPMS.OUT",
    },
]
