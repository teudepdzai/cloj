#!/usr/bin/env python3
# -*- coding: utf-8 -*-
PROBLEMS = [
    {
        "slug": "demtu",
        "title": "Đếm từ",
        "desc": (
            "Cho xâu `S` tối đa 255 ký tự gồm các chữ cái, chữ số và dấu cách. "
            "Hãy đếm xem xâu `S` có bao nhiêu từ.\n\n"
            "Một từ là một hoặc nhiều kí tự viết liền nhau (không chứa dấu cách), "
            "các từ được ngăn cách bởi một hoặc nhiều dấu cách."
        ),
        "inp": "Tệp văn bản **DEMTU.INP** gồm một dòng duy nhất chứa xâu `S` (độ dài không quá 255 ký tự).",
        "out": "Ghi ra tệp văn bản **DEMTU.OUT** một dòng duy nhất chứa số từ đếm được.",
        "samples": [("Ha Noi  tp vi hoa   binh.", "6")],
        "infile": "DEMTU.INP",
        "outfile": "DEMTU.OUT",
    },
    {
        "slug": "tinhtong",
        "title": "Tính tổng",
        "desc": (
            "Cho xâu `S` tối đa 255 ký tự gồm các chữ cái, chữ số và dấu cách. "
            "Hãy tính tổng các số trong xâu `S`.\n\n"
            "Một số được tạo bởi một hoặc nhiều kí tự số viết liền nhau. "
            "Các kí tự không phải chữ số được bỏ qua khi tính tổng."
        ),
        "inp": "Tệp văn bản **TINHTONG.INP** gồm một dòng duy nhất chứa xâu `S` (độ dài không quá 255 ký tự).",
        "out": "Ghi ra tệp văn bản **TINHTONG.OUT** một dòng duy nhất chứa tổng đã tính được.",
        "samples": [("toan 5000, ly 4500, hoa 4300a", "13800")],
        "infile": "TINHTONG.INP",
        "outfile": "TINHTONG.OUT",
    },
    {
        "slug": "tltp",
        "title": "Đổi từ hệ đếm thập lục phân sang hệ đếm thập phân",
        "desc": (
            "Cho xâu `S` tối đa 15 kí tự biểu diễn một số trong hệ đếm cơ số 16 "
            "(gồm các chữ số `0-9` và các chữ cái `A-F`). Hãy đổi `S` từ hệ đếm cơ số 16 "
            "sang hệ đếm thập phân."
        ),
        "inp": "Tệp văn bản **TLPTP.INP** gồm một dòng duy nhất chứa xâu `S`.",
        "out": "Ghi ra tệp văn bản **TLPTP.OUT** một dòng duy nhất chứa số trong hệ đếm thập phân đã đổi được.",
        "samples": [("1E", "30")],
        "infile": "TLPTP.INP",
        "outfile": "TLPTP.OUT",
    },
    {
        "slug": "chuanhoa",
        "title": "Chuẩn hóa họ và tên",
        "desc": (
            "Cho xâu `S` là họ và tên người Việt, tối đa 50 kí tự chữ cái và dấu cách. "
            "Hãy chuẩn hóa xâu họ và tên trên: xóa các dấu cách thừa nếu có (ở đầu, cuối và "
            "giữa các từ); kí tự đầu tiên của mỗi từ viết in hoa, các kí tự còn lại viết in thường."
        ),
        "inp": "Tệp văn bản **CHUANHOA.INP** gồm một dòng duy nhất chứa xâu `S`.",
        "out": "Ghi ra tệp văn bản **CHUANHOA.OUT** một dòng duy nhất chứa xâu `S` đã được chuẩn hóa.",
        "samples": [("nGuyEn Le  truOng  thanH", "Nguyen Le Truong Thanh")],
        "infile": "CHUANHOA.INP",
        "outfile": "CHUANHOA.OUT",
    },
    {
        "slug": "tachhdt",
        "title": "Tách họ, đệm, tên",
        "desc": (
            "Cho xâu `S` là họ và tên người Việt đã được chuẩn hóa (các từ cách nhau đúng một "
            "dấu cách), tối đa 50 kí tự chữ cái và dấu cách. Hãy viết họ, đệm và tên, mỗi loại "
            "trên một dòng.\n\n"
            "Họ là từ đầu tiên, tên là từ cuối cùng, đệm là các từ nằm giữa họ và tên (nếu có)."
        ),
        "inp": "Tệp văn bản **TACHHDT.INP** gồm một dòng duy nhất chứa xâu `S` đã chuẩn hóa.",
        "out": (
            "Ghi ra tệp văn bản **TACHHDT.OUT** gồm 3 dòng: dòng thứ nhất chứa họ, "
            "dòng thứ hai chứa đệm và dòng thứ ba chứa tên."
        ),
        "samples": [("Nguyen Le Truong Thanh", "Nguyen\nLe Truong\nThanh")],
        "infile": "TACHHDT.INP",
        "outfile": "TACHHDT.OUT",
    },
]
