#!/usr/bin/env python3
# -*- coding: utf-8 -*-
PROBLEMS = [
    {
        "slug": "kitukn",
        "title": "Ký tự khác nhau",
        "desc": (
            "Cho xâu `S` tối đa 255 ký tự gồm các chữ cái, chữ số và dấu cách. Hãy đếm xem "
            "xâu `S` có bao nhiêu kí tự chữ cái, chữ số khác nhau (chữ cái thường và chữ cái hoa "
            "coi là một, ví dụ `'a'` và `'A'` coi là 1 kí tự). Dấu cách không được tính."
        ),
        "inp": "Tệp văn bản **KITUKN.INP** gồm một dòng duy nhất chứa xâu `S`.",
        "out": "Ghi ra tệp văn bản **KITUKN.OUT** một số nguyên duy nhất là số lượng chữ cái, chữ số khác nhau trong `S`.",
        "samples": [("abcDaabc123ba12AB", "7")],
        "infile": "KITUKN.INP",
        "outfile": "KITUKN.OUT",
    },
    {
        "slug": "uocchuoi",
        "title": "Ước chuỗi",
        "desc": (
            "Cho một xâu `S` (tối đa 1000 ký tự) chỉ gồm các chữ cái in thường. Xâu `X` được gọi "
            "là ước của xâu `S` nếu `X` có độ dài ngắn nhất và khi ghép một số lần `X` ta thu "
            "được xâu `S`."
        ),
        "inp": "Tệp văn bản **UOCCHUOI.INP** gồm một dòng duy nhất chứa xâu `S`.",
        "out": "Ghi ra tệp văn bản **UOCCHUOI.OUT** xâu `X` là ước của xâu `S`.",
        "samples": [("abababab", "ab"), ("abc", "abc")],
        "infile": "UOCCHUOI.INP",
        "outfile": "UOCCHUOI.OUT",
    },
    {
        "slug": "xaucon",
        "title": "Xâu con",
        "desc": (
            "Cho hai xâu `X` và `Y` chỉ chứa các chữ cái in hoa. Trong đó xâu `X` là xâu vòng tròn, "
            "tức là sau `X1` là `X2`, sau `X2` là `X3`, ..., sau `Xn-1` là `Xn` và sau `Xn` là `X1`. "
            "Hãy đưa ra tất cả các vị trí (đánh số từ 1) mà `Y` xuất hiện trong xâu `X`."
        ),
        "inp": (
            "Tệp văn bản **XAUCON.INP** gồm hai dòng:\n\n"
            "- Dòng đầu chứa xâu `X`;\n"
            "- Dòng thứ hai chứa xâu `Y`."
        ),
        "out": (
            "Ghi ra tệp văn bản **XAUCON.OUT** các vị trí xuất hiện của `Y` trong `X` theo thứ tự "
            "tăng dần, cách nhau bởi dấu cách."
        ),
        "samples": [("ABCCABC\nCAB", "4 7")],
        "infile": "XAUCON.INP",
        "outfile": "XAUCON.OUT",
    },
    {
        "slug": "xaucondx",
        "title": "Xâu con đối xứng",
        "desc": (
            "Một xâu được gọi là đối xứng nếu nó không có ít hơn một ký tự và nếu đọc từ trái sang "
            "phải và từ phải sang trái đều giống nhau.\n\n"
            "Cho xâu `S` có chiều dài `n` (`1 ≤ n ≤ 1000`). Hãy tìm chiều dài xâu con đối xứng dài "
            "nhất của `S`. Xâu con của `S` là dãy các ký tự liên tiếp nhau trong `S`."
        ),
        "inp": (
            "Tệp văn bản **XAUCONDX.INP** gồm hai dòng:\n\n"
            "- Dòng đầu ghi giá trị `n` là độ dài của xâu `S`;\n"
            "- Dòng thứ hai là xâu `S`."
        ),
        "out": "Ghi ra tệp văn bản **XAUCONDX.OUT** một số nguyên duy nhất là độ dài xâu con đối xứng dài nhất.",
        "samples": [("10\nABCABCBABB", "5")],
        "infile": "XAUCONDX.INP",
        "outfile": "XAUCONDX.OUT",
    },
    {
        "slug": "banphim",
        "title": "Bàn phím hỏng",
        "desc": (
            "Bình đang thực hành gõ văn bản trên phòng máy của nhà trường. Thật không may, bàn phím "
            "của Bình bị hỏng một số phím, do đó, khi Bình gõ vào một phím hỏng một lần thì kí tự "
            "tương ứng trên bàn phím có thể xuất hiện nhiều lần trên màn hình soạn thảo. Ví dụ, "
            "Bình gõ từ `\"hello\"` trên màn hình có thể xuất hiện một trong các từ sau: "
            "`\"hello\"`, `\"hhhello\"`, `\"hheelllloo\"`, nhưng sẽ không xuất hiện các từ "
            "`\"hell\"`, `\"helo\"`, `\"hlllooo\"`. Với mỗi từ mẫu, hãy xác định xem Bình đã gõ "
            "đúng trật tự từ mẫu hay không. Các xâu gồm các chữ cái in thường tiếng Anh."
        ),
        "inp": (
            "Tệp văn bản **BANPHIM.INP**:\n\n"
            "- Dòng đầu là số `T`, số lượng cặp từ cần kiểm tra. Mỗi cặp từ nằm trên 2 dòng:\n"
            "  - Dòng thứ nhất chứa xâu kí tự `s` là xâu mẫu;\n"
            "  - Dòng thứ hai là xâu kí tự do Bình gõ."
        ),
        "out": (
            "Ghi ra tệp văn bản **BANPHIM.OUT**: với mỗi cặp từ cần kiểm tra, ghi ra `YES` nếu "
            "Bình đã gõ đúng từ mẫu, ngược lại ghi ra `NO`. Mỗi kết quả nằm trên một dòng."
        ),
        "samples": [("3\nhello\nhello\nhello\nhhhello\nhello\nhheloo", "YES\nYES\nNO")],
        "infile": "BANPHIM.INP",
        "outfile": "BANPHIM.OUT",
    },
]
