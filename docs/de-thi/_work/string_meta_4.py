#!/usr/bin/env python3
# -*- coding: utf-8 -*-
PROBLEMS = [
    {
        "slug": "xuathiendt",
        "title": "Ký tự duy nhất đầu tiên",
        "desc": (
            "Một xâu ký tự `s` gồm toàn chữ cái tiếng Anh in thường. Hãy tìm vị trí đầu tiên của "
            "ký tự xuất hiện duy nhất một lần trong xâu `s`. Các ký tự trong xâu `s` được đánh số "
            "từ 1, 2, 3, ... Nếu không có ký tự nào như vậy thì in ra số `-1`."
        ),
        "inp": (
            "Tệp văn bản **XUATHIENDT.INP**:\n\n"
            "- Dòng đầu chứa số nguyên `T` (`1 ≤ T ≤ 100`) là số bộ test cần kiểm tra;\n"
            "- `T` dòng tiếp theo, mỗi dòng chứa một xâu `s` có độ dài không quá 200 ký tự."
        ),
        "out": "Ghi ra tệp văn bản **XUATHIENDT.OUT** gồm `T` dòng, mỗi dòng ghi câu trả lời tương ứng.",
        "samples": [("4\nabcdbc\nabcdefabcde\nababab\na", "1\n6\n-1\n1")],
        "infile": "XUATHIENDT.INP",
        "outfile": "XUATHIENDT.OUT",
    },
    {
        "slug": "nenxau",
        "title": "Nén xâu",
        "desc": (
            "Người ta nén xâu bằng cách: nếu có `k` (`k > 2`) kí tự `C` liên tiếp nhau thì viết lại "
            "trong xâu dưới dạng `kC`. Cho xâu `S` gồm các kí tự là chữ cái `A..Z`, `a..z`. "
            "Hãy thực hiện nén xâu `S`.\n\n"
            "Khi nén, không phân biệt chữ hoa và chữ thường, kết quả đưa ra là chữ thường. "
            "Các nhóm kí tự giống nhau có độ dài 1 hoặc 2 được giữ nguyên (chuyển thành chữ thường)."
        ),
        "inp": "Tệp văn bản **NENXAU.INP** gồm một dòng duy nhất chứa xâu `S` (độ dài tối đa không quá 1000 kí tự).",
        "out": "Ghi ra tệp văn bản **NENXAU.OUT** một dòng duy nhất là kết quả nén xâu `S` (chữ thường).",
        "samples": [("Aaaabbccccdd", "4abb4cdd")],
        "infile": "NENXAU.INP",
        "outfile": "NENXAU.OUT",
    },
    {
        "slug": "gianenxau",
        "title": "Giải nén xâu",
        "desc": (
            "Người ta nén xâu bằng cách: nếu có `k` (`k > 2`) kí tự `C` liên tiếp nhau thì viết lại "
            "trong xâu dưới dạng `kC`. Cho xâu `X` là xâu đã được nén từ một xâu nào đó gồm các kí "
            "tự là chữ cái `A..Z`, `a..z`, trong đó các số liền nhau tạo thành một số đóng vai trò "
            "như `k` ở trên (độ dài các số liền nhau không quá 4 chữ số và không chứa số 0 vô nghĩa). "
            "Hãy thực hiện giải nén xâu `X`.\n\n"
            "Khi giải nén, không phân biệt chữ hoa và chữ thường, kết quả đưa ra là chữ thường."
        ),
        "inp": "Tệp văn bản **GIAINENXAU.INP** gồm một dòng duy nhất chứa xâu `X` (độ dài tối đa không quá 1000 kí tự).",
        "out": "Ghi ra tệp văn bản **GIAINENXAU.OUT** một dòng duy nhất là kết quả giải nén xâu `X` (chữ thường).",
        "samples": [("3a4bcc3d", "aaabbbbccddd")],
        "infile": "GIAINENXAU.INP",
        "outfile": "GIAINENXAU.OUT",
    },
    {
        "slug": "ktngoac",
        "title": "Kiểm tra ngoặc đúng",
        "desc": (
            "Cho xâu `S` tối đa 255 ký tự chỉ gồm các dấu mở ngoặc, đóng ngoặc tròn `(`, `)` và các "
            "chữ cái. Hãy xét xem có thể viết thêm một số toán hạng và dấu phép toán giữa các dấu đó "
            "để nhận được một biểu thức số học đúng không."
        ),
        "inp": "Tệp văn bản **KTNGOAC.INP** có nhiều dòng, mỗi dòng ghi một xâu kí tự `S`.",
        "out": (
            "Ghi ra tệp văn bản **KTNGOAC.OUT**, mỗi dòng tương ứng với một dòng trong tệp dữ liệu vào, "
            "ghi một trong ba thông báo:\n\n"
            "- `KHONGHOPLE` nếu xâu đọc được có chứa các kí tự khác với dấu `(` và `)`;\n"
            "- `DUNG` nếu xâu chỉ gồm các dấu `(` và `)` và có thể viết thêm một số toán hạng cùng dấu "
            "phép toán để có một biểu thức số học đúng;\n"
            "- `KHONGDUNG` nếu xâu chỉ gồm các dấu `(` và `)` nhưng không thể viết thêm để có một biểu "
            "thức số học đúng."
        ),
        "samples": [("(((abc))\n((()()))\n(()()))", "KHONGHOPLE\nDUNG\nKHONGDUNG")],
        "infile": "KTNGOAC.INP",
        "outfile": "KTNGOAC.OUT",
    },
    {
        "slug": "kstring",
        "title": "Chuỗi k-string",
        "desc": (
            "Một chuỗi được gọi là k-string là chuỗi ký tự có dạng lặp lại `k` lần một xâu nào đó. "
            "Ví dụ xâu `\"hoahoa\"` được gọi là xâu 2-string vì nó là kết quả của việc viết lặp lại "
            "2 lần xâu `\"hoa\"`.\n\n"
            "Cho số nguyên dương `k` và xâu ký tự `S`, hãy tìm cách sắp xếp lại thứ tự các ký tự "
            "trong `S` để xâu kết quả là một xâu k-string. Nếu không tồn tại, in ra `-1`."
        ),
        "inp": (
            "Tệp văn bản **KSTRING.INP**:\n\n"
            "- Dòng đầu chứa số nguyên `k` (`1 ≤ k ≤ 10^3`);\n"
            "- Dòng thứ hai chứa xâu `S` khác rỗng và chỉ gồm các ký tự chữ cái thường, độ dài không quá `10^4`."
        ),
        "out": (
            "Ghi ra tệp văn bản **KSTRING.OUT**: nếu có nhiều đáp án thỏa mãn yêu cầu thì chỉ cần in ra "
            "một đáp án bất kỳ; nếu không thực hiện được thì in ra `-1`."
        ),
        "samples": [
            ("2\naabb", "abab"),
            ("2\nabaa", "-1"),
            ("2\naabbccaaaa", "aaabcaaabc"),
        ],
        "infile": "KSTRING.INP",
        "outfile": "KSTRING.OUT",
    },
]
