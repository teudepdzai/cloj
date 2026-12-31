#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Meta cho 40 bai HSG Ha Noi (2015-2017, 2018-2022, 2023-2024, 2024-2025, 2025-2026)."""

C_30_30_40 = "[0-4] 30\n[5-9] 30\n[10-14] 40\n"
C_70_30 = "[0-9] 70\n[10-14] 30\n"
C_80_20 = "[0-11] 80\n[12-14] 20\n"
C_50_30_20 = "[0-7] 50\n[8-11] 30\n[12-14] 20\n"
C_40_40_20 = "[0-5] 40\n[6-11] 40\n[12-14] 20\n"
C_50_30_20_15 = "[0-7] 50\n[8-10] 20\n[11-13] 20\n[14] 10\n"

PROBLEMS = [
    # ===================== 2015 =====================
    {
        "slug": "hsg2015_b1_phuong_trinh",
        "year": "2015",
        "title": "Bài 1. Phương trình (2015)",
        "desc": (
            "Cho phương trình `ax + by = c`, với `a`, `b`, `c` là các số nguyên dương.\n\n"
            "Yêu cầu: Tìm số lượng cặp `(x, y)` với `x`, `y` nguyên dương là nghiệm của phương trình."
        ),
        "inp": "Tệp văn bản **CAU1.INP** gồm một dòng chứa ba số nguyên dương `a`, `b`, `c`.",
        "out": "Tệp văn bản **CAU1.OUT** ghi số lượng cặp nghiệm nguyên dương `(x, y)` của phương trình.",
        "constraints": "- `1 ≤ a, b, c ≤ 10^9`.",
        "samples": [("2 4 20", "4")],
        "infile": "CAU1.INP", "outfile": "CAU1.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2015_b2_chia_nhom",
        "year": "2015",
        "title": "Bài 2. Chia nhóm (2015)",
        "desc": (
            "Cho `n` số nguyên `a_1, a_2, ..., a_n`. Người ta muốn chia `n` số này thành các nhóm sao cho "
            "trong mỗi nhóm, hiệu của số lớn nhất và số nhỏ nhất không vượt quá số nguyên dương `h` cho trước.\n\n"
            "Yêu cầu: Xác định số lượng nhóm ít nhất khi chia nhóm `n` số đã cho thỏa mãn điều kiện trên."
        ),
        "inp": (
            "Tệp văn bản **CAU2.INP**:\n"
            "- Dòng đầu chứa hai số nguyên dương `n` và `h`;\n"
            "- Trong `n` dòng tiếp theo, dòng thứ `i` chứa số nguyên `a_i`."
        ),
        "out": "Tệp văn bản **CAU2.OUT** ghi số lượng nhóm ít nhất tìm được.",
        "constraints": "- `1 ≤ n ≤ 10^3`, `1 ≤ h ≤ 10^9`, `|a_i| ≤ 10^9`.",
        "samples": [("6 3\n-7\n27\n-5\n26\n28\n-6", "2")],
        "infile": "CAU2.INP", "outfile": "CAU2.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2015_b3_max_x",
        "year": "2015",
        "title": "Bài 3. Viết số lớn nhất từ các thừa số nguyên tố (2015)",
        "desc": (
            "Cho số nguyên dương `t`. Ta có thể biểu diễn `t = p_1 · p_2 · ... · p_k`, trong đó các `p_i` "
            "là các số nguyên tố (`k` có thể bằng 1). Tiếp theo, viết các số `p_1, p_2, ..., p_k` theo một thứ tự "
            "nào đó liên tiếp nhau để nhận được số nguyên dương `x`.\n\n"
            "Yêu cầu: Tìm giá trị lớn nhất của `x`."
        ),
        "inp": "Tệp văn bản **CAU3.INP** chứa số nguyên dương `t`.",
        "out": "Tệp văn bản **CAU3.OUT** ghi giá trị `x` lớn nhất tìm được.",
        "constraints": "- `2 ≤ t ≤ 10^9`.",
        "samples": [("476", "72217")],
        "infile": "CAU3.INP", "outfile": "CAU3.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2015_b4_bang_so",
        "year": "2015",
        "title": "Bài 4. Bảng số (2015)",
        "desc": (
            "Cho bảng số `A` gồm `m` hàng, `n` cột. Mỗi ô chứa một số nguyên dương gọi là giá trị của ô. "
            "Các ô (ít nhất là 2 ô) có cùng giá trị, kề cạnh hoặc kề đỉnh tạo thành một vùng số. Số lượng ô "
            "trong một vùng số gọi là diện tích của vùng số đó.\n\n"
            "Yêu cầu: Tính số lượng vùng số có trong bảng `A` và diện tích của vùng số lớn nhất."
        ),
        "inp": (
            "Tệp văn bản **CAU4.INP**:\n"
            "- Dòng đầu chứa hai số nguyên dương `m`, `n`;\n"
            "- Trong `m` dòng tiếp theo, mỗi dòng chứa `n` số nguyên dương là giá trị các ô của bảng."
        ),
        "out": (
            "Tệp văn bản **CAU4.OUT**:\n"
            "- Dòng đầu ghi số lượng các vùng số;\n"
            "- Dòng thứ hai ghi diện tích của vùng số lớn nhất."
        ),
        "constraints": "- `1 ≤ m, n ≤ 100`, mỗi giá trị ô `≤ 100`.",
        "samples": [
            ("5 6\n1 2 1 4 5 4\n1 3 1 4 5 4\n3 1 2 3 3 4\n2 2 4 5 3 3\n2 2 3 2 1 1", "8\n5"),
        ],
        "infile": "CAU4.INP", "outfile": "CAU4.OUT",
        "config": C_30_30_40,
    },
    # ===================== 2016 =====================
    {
        "slug": "hsg2016_b1_tich_du",
        "year": "2016",
        "title": "Bài 1. Tích lấy dư (2016)",
        "desc": (
            "Cho ba số nguyên dương `a`, `b`, `c`.\n\n"
            "Yêu cầu: Tìm số dư của phép chia tích các số nguyên trong đoạn `[a..b]` cho số `c`."
        ),
        "inp": "Tệp văn bản **CAU1.INP** chứa ba số `a`, `b`, `c`.",
        "out": "Tệp văn bản **CAU1.OUT** ghi số dư tìm được.",
        "constraints": "- `1 ≤ a ≤ b ≤ 10^4`, `1 ≤ c ≤ 10^9`.",
        "samples": [("5 10 11", "5")],
        "infile": "CAU1.INP", "outfile": "CAU1.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2016_b2_diem_thuong",
        "year": "2016",
        "title": "Bài 2. Điểm thưởng (2016)",
        "desc": (
            "Trong cuộc thi Tin học trẻ, mỗi thí sinh phải trả lời `n` câu hỏi. Ban tổ chức đưa ra `n` số điểm "
            "thưởng `a_1, a_2, ..., a_n`. Theo thể lệ, thí sinh trả lời đúng `k` câu hỏi (`1 ≤ k ≤ n`) sẽ nhận được "
            "số điểm thưởng bằng số lớn nhất trong các số `a_1, a_2, ..., a_k`.\n\n"
            "Yêu cầu: Xác định số điểm thưởng của thí sinh tương ứng với mỗi giá trị `k` từ `1` đến `n`."
        ),
        "inp": (
            "Tệp văn bản **CAU2.INP**:\n"
            "- Dòng đầu chứa số nguyên dương `n`;\n"
            "- Dòng thứ hai chứa `n` số nguyên dương `a_1, a_2, ..., a_n`."
        ),
        "out": (
            "Tệp văn bản **CAU2.OUT** ghi một dòng gồm `n` số là điểm thưởng cho thí sinh trả lời đúng "
            "lần lượt `1, 2, ..., n` câu hỏi."
        ),
        "constraints": "- `1 ≤ n ≤ 30000`, `1 ≤ a_i ≤ 1000`.",
        "samples": [("3\n6 1 7", "6 6 7")],
        "infile": "CAU2.INP", "outfile": "CAU2.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2016_b3_tim_xau",
        "year": "2016",
        "title": "Bài 3. Tìm xâu (2016)",
        "desc": (
            "Cho trước xâu kí tự `s` độ dài `n` chỉ chứa các chữ cái tiếng Anh. Bắt đầu từ xâu `s`, thực hiện "
            "phép hoán vị vòng quanh các kí tự sẽ nhận được một dãy gồm `m` xâu khác nhau (`m ≤ n`). Sau khi sắp xếp "
            "`m` xâu trong dãy nhận được theo thứ tự từ điển, xâu `s` ban đầu có vị trí thứ `k`.\n\n"
            "Yêu cầu: Cho biết xâu `x` là một trong `m` xâu nhận được từ `s` bằng cách hoán vị vòng quanh các kí tự "
            "và vị trí `k` của xâu `s`. Xác định xâu `s`. Trong trường hợp không xác định được `s` thì ghi `-1`."
        ),
        "inp": (
            "Tệp văn bản **CAU3.INP**:\n"
            "- Dòng đầu chứa số nguyên dương `k`;\n"
            "- Dòng thứ hai chứa xâu `x` có độ dài `n`."
        ),
        "out": "Tệp văn bản **CAU3.OUT** ghi xâu `s` tìm được hoặc `-1`.",
        "constraints": "- `1 ≤ k ≤ n ≤ 100`.",
        "samples": [("2\nABC", "BCA")],
        "infile": "CAU3.INP", "outfile": "CAU3.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2016_b4_di_chuyen_cay",
        "year": "2016",
        "title": "Bài 4. Di chuyển cây (2016)",
        "desc": (
            "Một vườn bách thảo hình chữ nhật gồm `m` hàng, `n` cột. Trong vườn có `k` loại cây khác nhau, đánh số "
            "từ `1` đến `k` (`k ≤ 100`). Mỗi ô chứa số nguyên dương `i` (`i ≤ k`) nếu trồng cây loại `i`, hoặc số `0` "
            "nếu không có cây. Người ta muốn giữ lại những hàng cây có ít nhất `t` cây liên nhau thuộc cùng một loại, "
            "nằm trên cùng một dòng hoặc cùng một cột. Những cây không thuộc hàng cây nào sẽ được di chuyển.\n\n"
            "Yêu cầu: Đếm số lượng cây cần phải di chuyển."
        ),
        "inp": (
            "Tệp văn bản **CAU4.INP**:\n"
            "- Dòng đầu chứa ba số nguyên dương `m`, `n`, `t`;\n"
            "- Trong `m` dòng tiếp theo, mỗi dòng chứa `n` số tự nhiên mô tả bản đồ vườn bách thảo."
        ),
        "out": "Tệp văn bản **CAU4.OUT** ghi số lượng cây cần phải di chuyển.",
        "constraints": "- `1 ≤ m, n, t ≤ 100`, các giá trị trong bảng từ `0` đến `k ≤ 100`.",
        "samples": [
            ("5 6 3\n1 3 3 3 3 4\n1 2 3 2 0 4\n3 2 2 2 4 4\n1 0 0 2 4 0\n1 2 3 0 4 4", "10"),
        ],
        "infile": "CAU4.INP", "outfile": "CAU4.OUT",
        "config": C_30_30_40,
    },
    # ===================== 2018 =====================
    {
        "slug": "hsg2018_b1_so_dac_biet",
        "year": "2018",
        "title": "Bài 1. Tìm số đặc biệt (2018)",
        "desc": (
            "Một số nguyên dương được gọi là đặc biệt nếu tổng bình phương các chữ số của nó (trong dạng biểu diễn "
            "thập phân) là một số nguyên tố. Ví dụ: `12` là số đặc biệt vì `1^2 + 2^2 = 5` là số nguyên tố.\n\n"
            "Yêu cầu: Cho số nguyên dương `n`, hãy tìm số đặc biệt nhỏ nhất lớn hơn `n`."
        ),
        "inp": "Tệp văn bản **CAU1.INP** chứa số nguyên dương `n`.",
        "out": "Tệp văn bản **CAU1.OUT** ghi số đặc biệt nhỏ nhất lớn hơn `n`.",
        "constraints": "- `1 ≤ n ≤ 10^9`.",
        "samples": [("11", "12")],
        "infile": "CAU1.INP", "outfile": "CAU1.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2018_b2_tang_qua",
        "year": "2018",
        "title": "Bài 2. Tặng quà (2018)",
        "desc": (
            "Trường ITS chuẩn bị `n` phần quà cho `n` thí sinh dự thi. Trên hộp quà thứ `i` có ghi số nguyên `a_i`. "
            "Sau khi tặng quà, trường sẽ có thêm những cặp quà đặc biệt cho mỗi cặp thí sinh có cặp số trên hộp quà là "
            "`a_i, a_j` (`i ≠ j`) mà `a_i + a_j = 0`.\n\n"
            "Yêu cầu: Cho biết trường phải chuẩn bị thêm bao nhiêu cặp quà đặc biệt."
        ),
        "inp": (
            "Tệp văn bản **CAU2.INP**:\n"
            "- Dòng thứ nhất chứa số nguyên dương `n`;\n"
            "- Dòng thứ hai chứa `n` số nguyên `a_1, a_2, ..., a_n` đôi một khác nhau."
        ),
        "out": "Tệp văn bản **CAU2.OUT** ghi số lượng cặp quà đặc biệt.",
        "constraints": "- `1 ≤ n ≤ 10^6`, `|a_i| ≤ 10^5`.",
        "samples": [("7\n6 -3 0 1 -1 3 2", "2")],
        "infile": "CAU2.INP", "outfile": "CAU2.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2018_b3_xau_chung",
        "year": "2018",
        "title": "Bài 3. Xâu chung lớn nhất (2018)",
        "desc": (
            "Cho hai xâu `X` và `Y` độ dài tối đa mỗi xâu không quá `1000` kí tự, bao gồm các chữ cái và các chữ số.\n\n"
            "Yêu cầu: Hãy tìm xâu `Z` là xâu con chung liên tiếp của hai xâu `X` và `Y` gồm toàn các chữ số tạo thành "
            "một số có giá trị lớn nhất."
        ),
        "inp": (
            "Tệp văn bản **CAU3.INP**:\n"
            "- Dòng thứ nhất chứa xâu `X`;\n"
            "- Dòng thứ hai chứa xâu `Y`."
        ),
        "out": "Tệp văn bản **CAU3.OUT** ghi xâu `Z` tìm được.",
        "constraints": "- `1 ≤ |X|, |Y| ≤ 1000`; các xâu chỉ gồm chữ cái và chữ số.",
        "samples": [("ab123abcba57\ncba12abcbad23", "23")],
        "infile": "CAU3.INP", "outfile": "CAU3.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2018_b4_lat_o",
        "year": "2018",
        "title": "Bài 4. Lật ô (2018)",
        "desc": (
            "Cho tấm bìa hình chữ nhật gồm `m` dòng và `n` cột, ô ở dòng `i`, cột `j` ghi số nguyên dương `a_ij`. "
            "Khi lật ô vuông có ghi số nguyên dương `a_ij` thì tất cả các ô vuông có ghi số nguyên bằng `a_ij` cũng "
            "được lật lên. Tùng có nhiều nhất `k` lần lật các ô vuông trên tấm bìa.\n\n"
            "Yêu cầu: Tìm cách lật ô vuông không quá `k` lần sao cho số ô vuông được lật là nhiều nhất."
        ),
        "inp": (
            "Tệp văn bản **CAU4.INP**:\n"
            "- Dòng đầu ghi ba số nguyên dương `m`, `n`, `k`;\n"
            "- `m` dòng tiếp theo, mỗi dòng ghi `n` số nguyên dương `a_ij`."
        ),
        "out": "Tệp văn bản **CAU4.OUT** ghi số lượng ô vuông nhiều nhất lật được.",
        "constraints": "- `1 ≤ m, n ≤ 300`, `1 ≤ k ≤ m·n`, `1 ≤ a_ij ≤ 10^3`.",
        "samples": [
            ("3 6 2\n1 2 1 3 1 1\n2 1 4 1 4 3\n1 2 1 4 1 1", "13"),
        ],
        "infile": "CAU4.INP", "outfile": "CAU4.OUT",
        "config": C_30_30_40,
    },
    # ===================== 2020 =====================
    {
        "slug": "hsg2020_b1_k_chu_so",
        "year": "2020",
        "title": "Bài 1. Tìm k chữ số (2020)",
        "desc": (
            "Cho hai số nguyên dương `n` và `k`. Ta định nghĩa `n! = 1 × 2 × 3 × ... × n`.\n\n"
            "Yêu cầu: Tìm `k` chữ số đầu tiên của `n!`, với `k` luôn nhỏ hơn hoặc bằng số chữ số của `n!`."
        ),
        "inp": "Tệp văn bản **CAU1.INP** chứa hai số `n` và `k`.",
        "out": "Tệp văn bản **CAU1.OUT** ghi `k` chữ số đầu tiên của `n!`.",
        "constraints": "- `1 ≤ k ≤ 18`, `1 ≤ n ≤ 10^3`.",
        "samples": [("10 3", "362")],
        "infile": "CAU1.INP", "outfile": "CAU1.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2020_b2_chu_de",
        "year": "2020",
        "title": "Bài 2. Chủ đề (2020)",
        "desc": (
            "Công ty HNP tổ chức một cuộc thi vẽ tranh cho thiếu nhi toàn thế giới. Có `n` bức tranh tham gia cuộc thi, "
            "bức tranh thứ `i` được phân loại theo chủ đề `a_i`.\n\n"
            "Yêu cầu: Xác định số chủ đề khác nhau trong cuộc thi."
        ),
        "inp": (
            "Tệp văn bản **CAU2.INP**:\n"
            "- Dòng đầu tiên chứa số nguyên `n`;\n"
            "- Dòng thứ hai chứa `n` số nguyên `a_1, a_2, ..., a_n`."
        ),
        "out": "Tệp văn bản **CAU2.OUT** ghi số lượng chủ đề khác nhau.",
        "constraints": "- `1 ≤ n ≤ 10^6`, `1 ≤ a_i ≤ 10^6`.",
        "samples": [("11\n1 2 3 4 5 1 2 1 2 7 5", "6")],
        "infile": "CAU2.INP", "outfile": "CAU2.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2020_b3_nt_lon_nhat",
        "year": "2020",
        "title": "Bài 3. Số nguyên tố lớn nhất (2020)",
        "desc": (
            "An chọn một số nguyên tố `P` và giấu vào xâu kí tự `T` sao cho `P` là số nguyên tố có giá trị lớn nhất "
            "trong số các số nguyên tố tạo được từ các xâu con liên tiếp của `T`.\n\n"
            "Yêu cầu: Cho xâu kí tự `T` có độ dài không quá `10^3` kí tự. Hãy tìm số nguyên tố `P` mà An đã giấu, biết "
            "`P` có giá trị nhỏ hơn `10^5`. Dữ liệu cho đảm bảo `T` chứa ít nhất một số nguyên tố."
        ),
        "inp": "Tệp văn bản **CAU3.INP** chứa xâu `T`.",
        "out": "Tệp văn bản **CAU3.OUT** ghi số `P` tìm được.",
        "constraints": "- `1 ≤ |T| ≤ 10^3`; `P < 10^5`.",
        "samples": [("tt1234#abchgsjid5426", "23")],
        "infile": "CAU3.INP", "outfile": "CAU3.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2020_b4_mua_hang",
        "year": "2020",
        "title": "Bài 4. Mua hàng khuyến mãi (2020)",
        "desc": (
            "Bình nhận được danh sách `n` loại mặt hàng khuyến mãi, loại thứ `i` có giá khuyến mãi `x_i` đồng, giá trị "
            "thực `y_i` đồng và số lượng `z_i`. Bình có `m` đồng để mua và muốn đạt tổng giá trị thực lớn nhất.\n\n"
            "Yêu cầu: Giúp Bình chọn số lượng `k_i` mỗi loại mặt hàng sao cho không vượt quá số tiền `m` và tổng giá trị "
            "thực lớn nhất. Nếu có nhiều cách chọn cùng đạt tổng giá trị lớn nhất, đưa ra cách chọn có `k_1` lớn nhất, "
            "rồi `k_2` lớn nhất, ..., rồi `k_n` lớn nhất (thứ tự từ điển của dãy `k`)."
        ),
        "inp": (
            "Tệp văn bản **CAU4.INP**:\n"
            "- Dòng đầu tiên chứa hai số nguyên dương `n` và `m`;\n"
            "- Trong `n` dòng tiếp theo, dòng thứ `i` ghi ba số nguyên dương `x_i`, `y_i`, `z_i`."
        ),
        "out": (
            "Tệp văn bản **CAU4.OUT**:\n"
            "- Dòng đầu là tổng giá trị đạt được;\n"
            "- Trong `n` dòng tiếp theo, dòng thứ `i` ghi số `k_i` là số lượng loại mặt hàng thứ `i` được chọn mua."
        ),
        "constraints": (
            "- `1 ≤ n ≤ 500`, `1 ≤ m ≤ 5·10^4`;\n"
            "- `1 ≤ x_i, y_i ≤ 10^4`, `1 ≤ z_i ≤ 100`."
        ),
        "samples": [
            ("5 14\n9 10 1\n2 3 3\n2 3 3\n3 6 4\n5 10 4", "28\n0\n0\n0\n3\n1"),
        ],
        "infile": "CAU4.INP", "outfile": "CAU4.OUT",
        "config": C_30_30_40,
    },
    # ===================== 2021 =====================
    {
        "slug": "hsg2021_b1_maxpro",
        "year": "2021",
        "title": "Bài 1. Tích lớn nhất – MAXPRO (2021)",
        "desc": (
            "Cho ba số nguyên `a`, `b`, `c` và một số nguyên dương `M`.\n\n"
            "Yêu cầu: Hãy tìm tích lớn nhất được tạo bởi hai trong ba số `a`, `b`, `c`. Vì kết quả có thể rất lớn nên "
            "chỉ cần in ra phần dư khi chia cho `M`."
        ),
        "inp": "Tệp văn bản **MAXPRO.INP** gồm bốn số nguyên `a`, `b`, `c`, `M` cách nhau một dấu cách.",
        "out": "Tệp văn bản **MAXPRO.OUT** ghi một số nguyên duy nhất là kết quả của bài toán.",
        "constraints": (
            "- Có 70% số test: `|a|, |b|, |c| ≤ 10^9`, `1 ≤ M ≤ 10^9`;\n"
            "- 30% số test còn lại: `|a|, |b|, |c| ≤ 10^18`, `1 ≤ M ≤ 10^18`."
        ),
        "samples": [("3 2 5 4", "3"), ("2 -3 -2 100", "6")],
        "infile": "MAXPRO.INP", "outfile": "MAXPRO.OUT",
        "config": C_70_30,
    },
    {
        "slug": "hsg2021_b2_vote",
        "year": "2021",
        "title": "Bài 2. Bỏ phiếu – VOTE (2021)",
        "desc": (
            "Danh sách thành viên công ty được đánh số từ `1` đến `N`, tương ứng với `N` ô trên phiếu bầu. Ban tổ chức "
            "thu được `N` phiếu bầu; trong mỗi phiếu, ô ghi `X` là bầu chọn cho người đó, ô ghi `0` là không bầu chọn "
            "(các trường hợp bầu chọn không hợp lệ coi là không bầu chọn).\n\n"
            "Yêu cầu: Đưa ra danh sách các nhân viên có phiếu bầu chọn cao nhất."
        ),
        "inp": (
            "Tệp văn bản **VOTE.INP**:\n"
            "- Dòng đầu tiên gồm số nguyên dương `N` là số lượng phiếu bầu chọn;\n"
            "- `N` dòng tiếp theo, mỗi dòng tương ứng là `N` giá trị của các phiếu đã bầu chọn."
        ),
        "out": (
            "Tệp văn bản **VOTE.OUT**:\n"
            "- Dòng đầu tiên ghi số lượng người được nhiều phiếu nhất và số lượng phiếu;\n"
            "- Dòng thứ hai ghi thứ tự tương ứng của những người được cao phiếu nhất theo thứ tự tăng dần."
        ),
        "constraints": (
            "- Có 70% số test: `N ≤ 1000`;\n"
            "- 30% số test còn lại: `N ≤ 5000`."
        ),
        "samples": [
            ("5\nX 0 X 0 X\nX 0 0 X X\n0 0 X 0 0\n0 X 0 X 0\n0 0 X X 0", "2 3\n3 4"),
        ],
        "infile": "VOTE.INP", "outfile": "VOTE.OUT",
        "config": C_70_30,
    },
    {
        "slug": "hsg2021_b4_itable",
        "year": "2021",
        "title": "Bài 4. Tăng băng – ITABLE (2021)",
        "desc": (
            "Cho một bảng hình vuông `A` có `N` dòng, `N` cột. Ban đầu tất cả các ô đều có giá trị bằng `0`. "
            "Thực hiện `T` thao tác tăng hình nón đối xứng trên bảng, mỗi thao tác gồm bốn số nguyên dương `k, rc, x, y`:\n"
            "- Khi `k = 1`, thực hiện tăng hình nón đối xứng trên dòng `rc` với dãy số từ `A(rc, x)` đến `A(rc, y)`;\n"
            "- Khi `k = 2`, thực hiện tăng hình nón đối xứng trên cột `rc` với dãy số từ `A(x, rc)` đến `A(y, rc)`.\n"
            "Tại vị trí `p` trong đoạn `[x, y]`, giá trị được tăng thêm là `min(p - x + 1, y - p + 1)`. "
            "Có `Q` câu hỏi, mỗi câu hỏi yêu cầu tìm giá trị của một ô của bảng sau khi thực hiện `T` thao tác."
        ),
        "inp": (
            "Tệp văn bản **ITABLE.INP**:\n"
            "- Dòng đầu tiên gồm hai số nguyên dương `N` và `T`;\n"
            "- `T` dòng sau, mỗi dòng gồm bốn số nguyên dương `k, rc, x, y`;\n"
            "- Dòng tiếp theo gồm số nguyên dương `Q`;\n"
            "- `Q` dòng sau, mỗi dòng chứa hai số nguyên dương `u, v` là tọa độ ô cần tìm giá trị."
        ),
        "out": "Tệp văn bản **ITABLE.OUT** gồm `Q` dòng, mỗi dòng in ra giá trị của một ô tương ứng.",
        "constraints": (
            "- `N ≤ 5000`, `T ≤ 10^5`, `Q ≤ 10^5`;\n"
            "- `k ∈ {1, 2}`, `rc, x, y ≤ N`; `u, v ≤ N`;\n"
            "- Có 50% số test: `T ≤ 5000`; 30% số test khác: `Q ≤ 500`; 20% số test còn lại không có ràng buộc gì thêm."
        ),
        "samples": [
            ("4 2\n1 2 1 4\n2 3 1 3\n3\n1 1\n2 2\n2 3", "0\n2\n4"),
        ],
        "infile": "ITABLE.INP", "outfile": "ITABLE.OUT",
        "config": C_50_30_20,
    },
    # ===================== 2022 =====================
    {
        "slug": "hsg2022_b1_drb",
        "year": "2022",
        "title": "Bài 1. Đua robot (2022)",
        "desc": (
            "Có hai robot chuyển động thẳng đều, cùng chiều trên cùng một con đường. Robot thứ nhất đang ở vị trí `S_1` "
            "di chuyển với vận tốc `V_1` m/s, robot thứ hai đang ở vị trí `S_2` di chuyển với vận tốc `V_2` m/s.\n\n"
            "Yêu cầu: Hỏi sau bao nhiêu lâu thì hai robot gặp nhau? In ra phần nguyên của thời gian gặp nhau; nếu hai "
            "robot không thể gặp nhau thì in ra `-1`."
        ),
        "inp": (
            "Tệp văn bản **DRB.INP**:\n"
            "- Dòng đầu tiên gồm số nguyên dương `S_1`;\n"
            "- Dòng thứ hai gồm số nguyên dương `V_1`;\n"
            "- Dòng thứ ba gồm số nguyên dương `S_2`;\n"
            "- Dòng thứ tư gồm số nguyên dương `V_2`."
        ),
        "out": "Tệp văn bản **DRB.OUT** ghi một số nguyên là phần nguyên thời gian hai robot gặp nhau, hoặc `-1`.",
        "constraints": "- `S_1, S_2, V_1, V_2 ≤ 10^9`; `S_1 ≠ S_2`.",
        "samples": [("2\n5\n7\n3", "2"), ("2\n3\n7\n5", "-1")],
        "infile": "DRB.INP", "outfile": "DRB.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2022_b2_arn",
        "year": "2022",
        "title": "Bài 2. Chuỗi ARN (2022)",
        "desc": (
            "Một chuỗi ARN `S` được mã hoá bằng xâu gồm các kí tự `A`, `U`, `G`, `X`. Người ta muốn cắt từ chuỗi ARN "
            "đó ra nhiều đoạn mạch `X` (cũng được mã hoá bằng xâu `X`) cho trước. Các đoạn mạch được cắt ra không được "
            "chồng lấn lên nhau và mỗi đoạn phải xuất hiện liên tiếp trong `S`.\n\n"
            "Yêu cầu: Từ chuỗi ARN `S` có thể cắt được ra tối đa bao nhiêu đoạn mạch `X`."
        ),
        "inp": (
            "Tệp văn bản **ARN.INP**:\n"
            "- Dòng đầu tiên gồm một xâu kí tự `S` mô tả chuỗi ARN;\n"
            "- Dòng thứ hai gồm một xâu kí tự `X` mô tả đoạn mạch cần cắt ra."
        ),
        "out": "Tệp văn bản **ARN.OUT** ghi một số nguyên duy nhất là kết quả của bài toán.",
        "constraints": "- Các xâu chỉ gồm các kí tự `A`, `U`, `G`, `X` và độ dài không quá `1000` kí tự.",
        "samples": [
            ("AUAUGXXAUGXGX\nAUGX", "2"),
            ("AAAAA\nAAA", "1"),
            ("AGAX\nU", "0"),
        ],
        "infile": "ARN.INP", "outfile": "ARN.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2022_b3_tbg",
        "year": "2022",
        "title": "Bài 3. Tải bài giảng (2022)",
        "desc": (
            "Một video bài giảng dài `Z` giây. Dung lượng mà video cần phát trong 1 giây là `X` MB, nhưng mạng nhà An "
            "chỉ tải được `Y` MB trong 1 giây. An muốn xem bài giảng không phải dừng lại giữa chừng. An quyết định trước "
            "khi bắt đầu xem sẽ đợi trước `T_0` giây để bài giảng được tải xuống một dung lượng nhất định. Một video được "
            "phát liên tục nếu tổng dung lượng tại thời điểm bất kì mà An đã tải về lớn hơn hoặc bằng tổng dung lượng của "
            "đoạn video tính đến thời điểm đó.\n\n"
            "Yêu cầu: Tìm lượng thời gian ít nhất `T_0` mà An phải đợi để có thể xem liên tục."
        ),
        "inp": "Tệp văn bản **TBG.INP** gồm một dòng chứa ba số nguyên dương `X, Y, Z`.",
        "out": "Tệp văn bản **TBG.OUT** ghi một số nguyên dương `T_0` là thời gian ít nhất An phải đợi.",
        "constraints": (
            "- Có 80% số test: `1 ≤ X, Y, Z ≤ 100`;\n"
            "- 20% số test còn lại: `1 ≤ X, Y, Z ≤ 10^5`, `Y < X`."
        ),
        "samples": [("4 1 1", "3"), ("10 3 2", "5")],
        "infile": "TBG.INP", "outfile": "TBG.OUT",
        "config": C_80_20,
    },
    {
        "slug": "hsg2022_b4_hcn",
        "year": "2022",
        "title": "Bài 4. Hình chữ nhật (2022)",
        "desc": (
            "Cho một hình chữ nhật gồm `N` dòng và `M` cột. Ô ở dòng thứ `i` và cột thứ `j` được gọi là ô `(i, j)` và có "
            "diện tích 1 đơn vị. Có `K` ô đã được điền sẵn kí tự `X`.\n\n"
            "Yêu cầu: Tìm hình chữ nhật con có diện tích lớn nhất chỉ chứa duy nhất một kí tự `X`."
        ),
        "inp": (
            "Tệp văn bản **HCN.INP**:\n"
            "- Dòng đầu tiên gồm ba số nguyên dương `N`, `M`, `K`;\n"
            "- `K` dòng sau, mỗi dòng gồm hai số nguyên dương `d`, `c` là chỉ số dòng và cột của ô điền kí tự `X`."
        ),
        "out": "Tệp văn bản **HCN.OUT** ghi diện tích của hình chữ nhật lớn nhất thỏa mãn yêu cầu.",
        "constraints": (
            "- Có 50% số test: `N, M ≤ 50`;\n"
            "- 30% số test khác: `N, M ≤ 500`;\n"
            "- 20% số test còn lại: `N, M ≤ 10^4`, `K ≤ 10^3`."
        ),
        "samples": [("4 5 4\n2 3\n2 5\n3 1\n4 4", "9")],
        "infile": "HCN.INP", "outfile": "HCN.OUT",
        "config": C_50_30_20,
    },
    {
        "slug": "hsg2022_b5_vni",
        "year": "2022",
        "title": "Bài 5. Cổ phiếu (2022)",
        "desc": (
            "Bình biết giá của một cổ phiếu VNI trong `N` ngày là `A_1, A_2, ..., A_N`. Biết rằng mỗi ngày Bình chỉ thực "
            "hiện một trong những hoạt động sau: mua một cổ phiếu VNI; bán số lượng cổ phiếu VNI bất kì mà Bình đang sở hữu; "
            "hoặc không thực hiện giao dịch nào.\n\n"
            "Yêu cầu: Bình thực hiện mua bán cổ phiếu VNI như thế nào để thu được lợi nhuận lớn nhất nếu anh ấy tham gia "
            "mua bán bắt đầu từ ngày thứ `T` cho trước? Trả lời cho `Q` truy vấn `T`."
        ),
        "inp": (
            "Tệp văn bản **VNI.INP**:\n"
            "- Dòng đầu tiên gồm số nguyên dương `N` là số ngày biết giá cổ phiếu;\n"
            "- Dòng thứ hai gồm `N` số nguyên dương `A_1, A_2, ..., A_N`;\n"
            "- Dòng thứ ba gồm một số nguyên dương `Q` là số lượng truy vấn;\n"
            "- `Q` dòng sau, mỗi dòng gồm một số nguyên dương `T` (`1 ≤ T ≤ N`)."
        ),
        "out": "Tệp văn bản **VNI.OUT** gồm `Q` dòng, mỗi dòng là lợi nhuận lớn nhất ở truy vấn tương ứng.",
        "constraints": (
            "- `N ≤ 10^5`, `A_i ≤ 10^5`, `Q ≤ 10^5`;\n"
            "- Có 50% số test: `N ≤ 1000`, `Q = 1`;\n"
            "- 30% số test khác: `N ≤ 10^5`, `Q = 1`;\n"
            "- 20% số test còn lại: không có giới hạn gì thêm ngoài ràng buộc chung."
        ),
        "samples": [("4\n1 2 5 4\n2\n1\n3", "7\n0")],
        "infile": "VNI.INP", "outfile": "VNI.OUT",
        "config": C_50_30_20,
    },
    # ===================== 2023-2024 =====================
    {
        "slug": "hsg2023_b1_hoahoc",
        "year": "2023–2024",
        "title": "Bài 1. Hóa học (2023–2024)",
        "desc": (
            "Cho phương trình hóa học: `3Fe + 2O_2 → Fe_3O_4`. Cho biết số mol của `Fe` là `A`, số mol của `O_2` là `B`.\n\n"
            "Yêu cầu: Hãy lập trình đưa ra phần nguyên số mol của chất sản phẩm `Fe_3O_4`."
        ),
        "inp": "Tệp văn bản **HOAHOC.INP** gồm một dòng duy nhất chứa hai số tự nhiên `A` và `B`.",
        "out": "Tệp văn bản **HOAHOC.OUT** ghi một số tự nhiên duy nhất là kết quả của bài toán.",
        "constraints": "- `A ≤ 10^18`, `B ≤ 10^18`.",
        "samples": [("10 10", "3")],
        "infile": "HOAHOC.INP", "outfile": "HOAHOC.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2023_b2_uocchung",
        "year": "2023–2024",
        "title": "Bài 2. Ước chung (2023–2024)",
        "desc": (
            "Cho trước hai số nguyên dương `A` và `B`.\n\n"
            "Yêu cầu: Hãy lập trình đưa ra ước chung lớn thứ hai của `A` và `B` (ước chung lớn nhất là `gcd(A, B)`, "
            "ước chung lớn thứ hai là ước chung lớn nhất còn lại sau khi loại bỏ `gcd(A, B)`)."
        ),
        "inp": "Tệp văn bản **UOCCHUNG.INP** gồm một dòng duy nhất chứa hai số tự nhiên `A` và `B`.",
        "out": "Tệp văn bản **UOCCHUNG.OUT** ghi một số nguyên dương duy nhất là kết quả của bài toán.",
        "constraints": (
            "- Có 80% số test: `A ≤ 1000`, `B ≤ 1000`;\n"
            "- 20% số test còn lại: `A ≤ 10^12`, `B ≤ 10^12`;\n"
            "- Dữ liệu thử luôn đảm bảo `A` và `B` có ít nhất hai ước chung (`gcd(A, B) > 1`)."
        ),
        "samples": [("30 40", "5")],
        "infile": "UOCCHUNG.INP", "outfile": "UOCCHUNG.OUT",
        "config": C_80_20,
    },
    {
        "slug": "hsg2023_b3_trochoi",
        "year": "2023–2024",
        "title": "Bài 3. Trò chơi (2023–2024)",
        "desc": (
            "Nhân vật của bạn có `N` kĩ năng được đánh số từ `1` đến `N`. Kĩ năng thứ `i` có hai loại chỉ số tăng tiến "
            "là `s_i` và `e_i`. Trong lần đầu tiên tăng cấp kĩ năng thứ `i`, nhân vật nhận được `s_i + e_i` chỉ số sức mạnh; "
            "trong các lần tiếp theo tăng cấp kĩ năng thứ `i`, nhân vật chỉ nhận được thêm `e_i` chỉ số sức mạnh. Bạn có thể "
            "tăng cấp một kĩ năng bất kì không giới hạn số lần. Trò chơi diễn ra trong `M` phút, mỗi phút nhân vật nhận được "
            "một lần tăng cấp kĩ năng.\n\n"
            "Yêu cầu: Tìm chỉ số sức mạnh lớn nhất mà nhân vật có thể đạt được sau `M` phút chơi."
        ),
        "inp": (
            "Tệp văn bản **TROCHOI.INP**:\n"
            "- Dòng đầu tiên chứa hai số nguyên dương `N` và `M`;\n"
            "- Trong `N` dòng tiếp theo, dòng thứ `i` chứa hai số nguyên dương `s_i` và `e_i`."
        ),
        "out": "Tệp văn bản **TROCHOI.OUT** ghi một số nguyên dương duy nhất là chỉ số sức mạnh lớn nhất.",
        "constraints": (
            "- `1 ≤ N ≤ 10^5`, `1 ≤ M ≤ 10^9`, `s_i, e_i ≤ 10^9`;\n"
            "- Có 40% số test: `M = 2`; 40% số test: `M ≤ 100`; 20% số test còn lại: không có ràng buộc gì thêm."
        ),
        "samples": [("3 4\n2 2\n2 5\n5 1", "23")],
        "infile": "TROCHOI.INP", "outfile": "TROCHOI.OUT",
        "config": C_40_40_20,
    },
    {
        "slug": "hsg2023_b4_robot",
        "year": "2023–2024",
        "title": "Bài 4. Robot (2023–2024)",
        "desc": (
            "Cho một bảng số nguyên dương `A` có `N` hàng, `M` cột và một số nguyên dương `K`. Số nằm ở hàng `i`, cột `j` "
            "có tọa độ `(i, j)` và giá trị `A_ij`. Một con robot đang đứng ở ô `(1, 1)` và cần di chuyển đến ô `(N, M)`. "
            "Khi đứng ở ô `(i, j)`, robot chỉ có thể di chuyển vào ba ô `(i, j+1)`, `(i+1, j)` hoặc `(i+1, j+1)`. Có `Q` "
            "truy vấn, mỗi truy vấn gồm một số tự nhiên `X` (`X < K`).\n\n"
            "Yêu cầu: Với mỗi truy vấn, cho biết đường đi của robot từ `(1, 1)` đến `(N, M)` có thể đi qua nhiều nhất bao "
            "nhiêu ô `(i, j)` thỏa mãn `A_ij mod K = X`."
        ),
        "inp": (
            "Tệp văn bản **ROBOT.INP**:\n"
            "- Dòng đầu tiên chứa ba số nguyên dương `N, M, Q, K`;\n"
            "- Trong `N` dòng tiếp theo, dòng thứ `i` chứa `M` số nguyên dương biểu diễn bảng `A`;\n"
            "- Trong `Q` dòng tiếp theo, mỗi dòng chứa một số tự nhiên `X` thể hiện truy vấn tương ứng."
        ),
        "out": "Tệp văn bản **ROBOT.OUT** gồm `Q` dòng, mỗi dòng chứa một số tự nhiên là kết quả của truy vấn tương ứng.",
        "constraints": (
            "- `1 ≤ N, M ≤ 1000`, `1 ≤ Q ≤ 10^5`, `1 ≤ K ≤ 10^9`, `1 ≤ A_ij ≤ 10^9`;\n"
            "- Có 20% số test: `M = 1`; 20% số test: `M = 2, Q ≤ 1000`; 30% số test: `M, N, K ≤ 300`; "
            "30% số test còn lại: không có ràng buộc gì thêm."
        ),
        "samples": [
            ("3 4 2 6\n1 1 1 7\n2 8 9 1\n1 3 4 2\n1\n2", "5\n3"),
        ],
        "infile": "ROBOT.INP", "outfile": "ROBOT.OUT",
        "config": "[0-2] 20\n[3-5] 20\n[6-9] 30\n[10-14] 30\n",
    },
    {
        "slug": "hsg2023_b5_doantot",
        "year": "2023–2024",
        "title": "Bài 5. Đoạn tốt (2023–2024)",
        "desc": (
            "Một đoạn thẳng trên trục số được biểu diễn bởi hai số `L, R` lần lượt là điểm đầu và điểm cuối. Một tập hợp "
            "đẹp là tập hợp mà mỗi đoạn thẳng trong tập hợp đó có ít nhất 1 điểm chung với một đoạn khác trong tập; tập hợp "
            "chỉ có 1 đoạn thẳng là tập hợp đẹp. Độ tốt của một tập hợp đẹp là số lượng đoạn thẳng trong tập hợp đó.\n\n"
            "Có `N` đoạn thẳng được đánh số từ `1` đến `N`. Thêm lần lượt các đoạn thẳng theo thứ tự từ `1` đến `N`: nếu đoạn "
            "mới có điểm chung với một tập hợp đẹp đã có thì thêm vào tập hợp đó; nếu không có điểm chung với tập hợp đẹp nào "
            "thì tạo tập hợp mới; nếu hai tập hợp đẹp giao nhau thì gộp lại.\n\n"
            "Yêu cầu: Sau khi thêm đoạn thẳng thứ `i`, tính tích độ tốt của các tập hợp đẹp lúc đó, chia dư cho `10^9 + 7`."
        ),
        "inp": (
            "Tệp văn bản **DOANTOT.INP**:\n"
            "- Dòng đầu tiên là số nguyên dương `N`;\n"
            "- Trong `N` dòng tiếp theo, dòng thứ `i` chứa hai số nguyên dương `L_i`, `R_i`."
        ),
        "out": (
            "Tệp văn bản **DOANTOT.OUT** gồm `N` dòng, dòng thứ `i` chứa số tích độ tốt của các tập hợp đẹp sau khi thêm "
            "đoạn thẳng thứ `i`, chia dư cho `10^9 + 7`."
        ),
        "constraints": (
            "- `1 ≤ N ≤ 10^5`, `1 ≤ L_i ≤ R_i ≤ 10^9`;\n"
            "- Có 30% số test: `L_i = R_i`, `N ≤ 30`; 50% số test: `R_i ≤ 1000`; 20% số test còn lại: không có ràng buộc gì thêm."
        ),
        "samples": [
            ("6\n1 3\n4 5\n5 7\n3 4\n8 10\n9 11", "1\n1\n2\n4\n4\n8"),
        ],
        "infile": "DOANTOT.INP", "outfile": "DOANTOT.OUT",
        "config": "[0-4] 30\n[5-11] 50\n[12-14] 20\n",
    },
    # ===================== 2025-2026 =====================
    {
        "slug": "hsg2025_b1_choxuan",
        "year": "2025–2026",
        "title": "Bài 1. Chợ xuân (2025–2026)",
        "desc": (
            "Nhà trường tổ chức Hội chợ xuân kéo dài trong 7 ngày, giá thuê một gian hàng là `K` đồng/ngày. Lớp An có `N` "
            "đồng, muốn thuê một gian hàng trong 7 ngày để bán thiệp.\n\n"
            "Yêu cầu: Hỏi số tiền còn lại sau khi thuê gian hàng của lớp An là bao nhiêu? Nếu không đủ tiền thuê trong 7 ngày "
            "thì ghi ra `-1`."
        ),
        "inp": (
            "Tệp văn bản **CHOXUAN.INP**:\n"
            "- Dòng đầu tiên chứa một số nguyên dương `N` là số tiền lớp An có;\n"
            "- Dòng thứ hai chứa một số nguyên dương `K` là giá thuê gian hàng trong một ngày."
        ),
        "out": "Tệp văn bản **CHOXUAN.OUT** ghi một số nguyên là số tiền còn lại của lớp An, hoặc `-1` nếu không đủ tiền.",
        "constraints": "- `1 ≤ N, K ≤ 10^9`.",
        "samples": [
            ("1000000\n50000", "650000"),
            ("350000\n50000", "0"),
            ("200000\n50000", "-1"),
        ],
        "infile": "CHOXUAN.INP", "outfile": "CHOXUAN.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2025_b2_canbang",
        "year": "2025–2026",
        "title": "Bài 2. Cân bằng (2025–2026)",
        "desc": (
            "Cho dãy số nguyên `A` gồm `N` phần tử phân biệt `A_1, A_2, ..., A_N` và số nguyên dương `K`. Phần tử `A_i` được "
            "gọi là “cân bằng K” nếu trong dãy xuất hiện phần tử có giá trị bằng `A_i + K` và `A_i - K`.\n\n"
            "Yêu cầu: Đếm số lượng phần tử “cân bằng K” của dãy số `A`."
        ),
        "inp": (
            "Tệp văn bản **CANBANG.INP**:\n"
            "- Dòng đầu tiên chứa hai số nguyên dương `N` và `K`;\n"
            "- Dòng thứ hai chứa `N` số nguyên `A_1, A_2, ..., A_N`."
        ),
        "out": "Tệp văn bản **CANBANG.OUT** ghi một số nguyên là kết quả của bài toán.",
        "constraints": (
            "- `N ≤ 10^5`, `K ≤ 10^9`, `|A_i| ≤ 10^9`;\n"
            "- Có 70% số test: `K = 1`, `N ≤ 1000`, `0 ≤ A_i ≤ 1000`;\n"
            "- 20% số test tiếp theo: `K = 1`, `0 ≤ A_i ≤ 10^6`;\n"
            "- 10% số test còn lại: không có ràng buộc gì thêm."
        ),
        "samples": [
            ("6 1\n4 1 7 8 5 6", "3"),
            ("6 2\n4 -1 7 8 5 6", "1"),
        ],
        "infile": "CANBANG.INP", "outfile": "CANBANG.OUT",
        "config": "[0-9] 70\n[10-12] 20\n[13-14] 10\n",
    },
    {
        "slug": "hsg2025_b3_khoangcach",
        "year": "2025–2026",
        "title": "Bài 3. Khoảng cách (2025–2026)",
        "desc": (
            "Điền 26 kí tự Tiếng Anh in thường theo thứ tự từ điển thành một vòng tròn cách đều nhau 1 đơn vị. Khoảng cách "
            "giữa hai kí tự là số bước di chuyển ngắn nhất từ kí tự này đến kí tự kia trên vòng tròn. Khoảng cách của một xâu "
            "là khoảng cách lớn nhất giữa hai kí tự bất kì của xâu đó. Cho xâu `S` gồm `N` kí tự và `Q` truy vấn, mỗi truy vấn "
            "yêu cầu tính khoảng cách của xâu con từ vị trí `L` đến vị trí `R`.\n\n"
            "Yêu cầu: Trả lời các truy vấn."
        ),
        "inp": (
            "Tệp văn bản **KHOANGCACH.INP**:\n"
            "- Dòng đầu tiên chứa xâu `S` chỉ gồm các kí tự Tiếng Anh in thường gồm `N` kí tự;\n"
            "- Dòng thứ hai chứa số nguyên `Q`;\n"
            "- `Q` dòng tiếp theo, mỗi dòng gồm hai số nguyên `L, R` mô tả đoạn con của xâu `S`."
        ),
        "out": "Tệp văn bản **KHOANGCACH.OUT** gồm `Q` dòng, mỗi dòng gồm một số nguyên là kết quả của truy vấn tương ứng.",
        "constraints": (
            "- `1 ≤ N ≤ 10^5`, `1 ≤ Q ≤ 10^5`, `1 ≤ L ≤ R ≤ N`;\n"
            "- Có 50% số test: `Q = 1`, `N ≤ 1000`; 20% số test: `Q = 1`; 20% số test: `N ≤ 1000`; "
            "10% số test còn lại: không có ràng buộc gì thêm."
        ),
        "samples": [("abcyzz\n3\n1 3\n2 5\n5 6", "2\n4\n0")],
        "infile": "KHOANGCACH.INP", "outfile": "KHOANGCACH.OUT",
        "config": C_50_30_20_15,
    },
    {
        "slug": "hsg2025_b4_xoadoan",
        "year": "2025–2026",
        "title": "Bài 4. Xóa đoạn (2025–2026)",
        "desc": (
            "Cho dãy số nguyên `A` gồm `N` phần tử `A_1, A_2, ..., A_N` và số nguyên `S`. Bạn có thể xóa đi một đoạn con "
            "liên tiếp bất kỳ trong dãy (chọn hai chỉ số `L, R` với `1 ≤ L ≤ R ≤ N` và xóa các phần tử `A_L, A_{L+1}, ..., A_R`). "
            "Quy ước: nếu xóa hết dãy thì tổng còn lại bằng 0.\n\n"
            "Yêu cầu: Tìm độ dài nhỏ nhất của đoạn con cần xóa sao cho tổng các phần tử còn lại của dãy không vượt quá `S`. "
            "Nếu không cần xóa đoạn nào thì kết quả là 0, nếu không có cách xóa thỏa mãn thì kết quả là `-1`."
        ),
        "inp": (
            "Tệp văn bản **XOADOAN.INP**:\n"
            "- Dòng đầu tiên chứa số nguyên dương `N`;\n"
            "- Dòng thứ hai chứa `N` số nguyên `A_1, A_2, ..., A_N`;\n"
            "- Dòng thứ ba chứa số nguyên `S`."
        ),
        "out": "Tệp văn bản **XOADOAN.OUT** gồm một số nguyên là kết quả của bài toán.",
        "constraints": (
            "- `1 ≤ N ≤ 10^5`, `|A_i| ≤ 10^9`, `|S| ≤ 10^12`;\n"
            "- Có 40% số test: `N ≤ 100`, `A_i ≥ 0`; 20% số test tiếp theo: `N ≤ 5000`, `A_i ≥ 0`; "
            "20% số test tiếp theo: `A_i ≥ 0`; 20% số test còn lại: không có ràng buộc gì thêm."
        ),
        "samples": [
            ("5\n4 -5 4 4 -2\n0", "2"),
            ("3\n4 2 1\n0", "3"),
            ("3\n1 2 3\n-2", "-1"),
            ("3\n1 2 0\n5", "0"),
        ],
        "infile": "XOADOAN.INP", "outfile": "XOADOAN.OUT",
        "config": "[0-5] 40\n[6-8] 20\n[9-11] 20\n[12-14] 20\n",
    },
    {
        "slug": "hsg2025_b5_bansung",
        "year": "2025–2026",
        "title": "Bài 5. Bắn súng (2025–2026)",
        "desc": (
            "Trong một buổi tập bắn súng, có `N` tấm bia được xếp thành một hàng dọc, đánh số từ `1` tới `N`. Độ bền ban đầu "
            "của tấm bia thứ `i` là `A_i`. Một tấm bia được coi là bị phá hủy nếu độ bền của nó giảm xuống nhỏ hơn hoặc bằng 0 "
            "(khi này coi độ bền của tấm bia là 0).\n\n"
            "Xạ thủ được quyền chọn một loại đạn có sức công phá `X` (với `X` là số nguyên dương tùy ý) để sử dụng cho toàn bộ "
            "buổi tập. Mỗi lần bắn, xạ thủ bắn một viên đạn thẳng dọc theo hàng các tấm bia; viên đạn sẽ trúng tấm bia đầu tiên "
            "chưa bị phá hủy (tấm bia thứ `i` có chỉ số nhỏ nhất và độ bền `A_i > 0`). Do đạn có tính xuyên phá nên sẽ gây ảnh hưởng "
            "lên tấm bia thứ `i` và các tấm bia thứ `j` phía sau nó (`j ≥ i`). Độ bền của tấm bia thứ `j` bị giảm một lượng theo "
            "công thức `max(0, X - (j - i)^2)`.\n\n"
            "Yêu cầu: Hãy tìm giá trị sức công phá `X` nhỏ nhất sao cho xạ thủ có thể phá hủy toàn bộ các tấm bia khi bắn không "
            "quá `K` lần."
        ),
        "inp": (
            "Tệp văn bản **BANSUNG.INP**:\n"
            "- Dòng đầu chứa hai số nguyên dương `N, K` tương ứng là số tấm bia và số lần bắn tối đa;\n"
            "- Dòng tiếp theo chứa `N` số nguyên dương mô tả dãy `A`."
        ),
        "out": "Tệp văn bản **BANSUNG.OUT** gồm một số nguyên dương `X` nhỏ nhất tìm được.",
        "constraints": (
            "- `N ≤ 2·10^5`, `K ≤ 10^9`, `A_i ≤ 10^9`;\n"
            "- Có 30% số test: `N, K ≤ 30`, `A_i ≤ 30`; 20% số test: `K = 1`; 30% số test: `N ≤ 1000`; "
            "20% số test còn lại: không có ràng buộc gì thêm."
        ),
        "samples": [
            ("6 3\n6 7 1 3 2 1", "5"),
            ("3 1\n3 7 3", "8"),
        ],
        "infile": "BANSUNG.INP", "outfile": "BANSUNG.OUT",
        "config": "[0-4] 30\n[5-7] 20\n[8-11] 30\n[12-14] 20\n",
    },
    # ===================== Bo sung: 2021 DELROW =====================
    {
        "slug": "hsg2021_b3_delrow",
        "year": "2021",
        "title": "Bài 3. Xóa dòng – DELROW (2021)",
        "desc": (
            "Cho một bảng hình chữ nhật gồm `N` dòng và `M` cột, các ô chứa các chữ cái in thường từ `'a'` đến `'z'`. "
            "Bảng có tính chất sau: ở mỗi cột, khi ghép các kí tự từ trên xuống dưới sẽ thu được một xâu đại diện, "
            "và các xâu đại diện của tất cả các cột đôi một khác nhau.\n\n"
            "Yêu cầu: Tìm cách xóa nhiều nhất các dòng (lần lượt từ dòng đầu tiên xuống dưới) của bảng để thu được "
            "một bảng mới vẫn giữ nguyên tính chất trên. Chỉ được xóa tối đa `N - 1` dòng."
        ),
        "inp": (
            "Tệp văn bản **DELROW.INP**:\n"
            "- Dòng đầu tiên chứa hai số nguyên dương `N` và `M`;\n"
            "- `N` dòng sau, mỗi dòng chứa một xâu độ dài `M` gồm các chữ cái in thường."
        ),
        "out": "Tệp văn bản **DELROW.OUT** gồm một số nguyên duy nhất là số dòng nhiều nhất có thể xóa.",
        "constraints": (
            "- `1 ≤ N, M ≤ 5000`;\n"
            "- Có 40% số test: `N, M ≤ 100`; 30% số test khác: `N, M ≤ 500`; "
            "30% số test còn lại: `N, M ≤ 5000`."
        ),
        "samples": [("5 4\nqwpt\nabcf\nbvoa\nabka\nbbhb", "2")],
        "infile": "DELROW.INP", "outfile": "DELROW.OUT",
        "config": "[0-5] 40\n[6-10] 30\n[11-14] 30\n",
    },
    # ===================== 2024-2025 =====================
    {
        "slug": "hsg2024_2025_b1_cathinh",
        "year": "2024–2025",
        "title": "Bài 1. Cắt hình (2024–2025)",
        "desc": (
            "Cho một tờ giấy hình chữ nhật kích thước `M` (cm) × `N` (cm) và một số tự nhiên `K`. "
            "Từ tờ giấy, ta cắt ra các hình vuông kích thước `K` (cm) × `K` (cm) sao cho chúng không chồng lên nhau.\n\n"
            "Yêu cầu: Nếu cắt được nhiều hình vuông nhất có thể thì diện tích phần giấy còn lại nhỏ nhất là bao nhiêu cm²?"
        ),
        "inp": (
            "Tệp văn bản **CATHINH.INP** gồm ba dòng:\n"
            "- Dòng thứ nhất chứa số tự nhiên `M`;\n"
            "- Dòng thứ hai chứa số tự nhiên `N`;\n"
            "- Dòng thứ ba chứa số tự nhiên `K`."
        ),
        "out": "Tệp văn bản **CATHINH.OUT** ghi một số nguyên duy nhất là diện tích còn lại nhỏ nhất.",
        "constraints": "- `1 ≤ M, N, K ≤ 10^9`.",
        "samples": [("8\n7\n3", "20")],
        "infile": "CATHINH.INP", "outfile": "CATHINH.OUT",
        "config": C_30_30_40,
    },
    {
        "slug": "hsg2024_2025_b2_machdna",
        "year": "2024–2025",
        "title": "Bài 2. Mạch DNA (2024–2025)",
        "desc": (
            "Cho mạch mã gốc DNA gồm bốn loại nucleotide `A`, `T`, `G`, `C`. Để tiết kiệm bộ nhớ, mạch mã gốc được nén "
            "thành một chuỗi `S` gồm các cặp (số lần xuất hiện liên tiếp, loại nucleotide). Ví dụ: mạch `AAACAATGGGGA` "
            "được nén thành `3A1C2A1T4G1A`.\n\n"
            "Các nucleotide ở hai mạch liên kết theo nguyên tắc bổ sung: `A` liên kết với `T`, `G` liên kết với `C`. "
            "Do đó biết trình tự trên một mạch có thể suy ra trình tự mạch còn lại.\n\n"
            "Yêu cầu: Cho chuỗi `S` mô tả mạch mã gốc sau khi nén, hãy xác định mạch bổ sung của mạch mã gốc sau khi giải nén."
        ),
        "inp": (
            "Tệp văn bản **MACHDNA.INP** chứa một chuỗi `S` có độ dài không vượt quá 1000. "
            "Dữ liệu đảm bảo chuỗi sau khi giải nén có độ dài không vượt quá `10^5`."
        ),
        "out": "Tệp văn bản **MACHDNA.OUT** ghi chuỗi kí tự là mạch bổ sung của mạch mã gốc sau khi giải nén.",
        "constraints": (
            "- `|S| ≤ 1000`, độ dài sau giải nén không vượt quá `10^5`;\n"
            "- Có 20% số test: `|S| = 2`, kí tự đầu là chữ số, kí tự thứ hai là một trong `A, T, G, C`; "
            "20% số test khác: chỉ có duy nhất một loại nucleotide; 40% số test khác: số lần xuất hiện liên tiếp "
            "của mỗi nucleotide nhỏ hơn 10; 20% số test còn lại không có ràng buộc gì thêm."
        ),
        "samples": [("5A2G1A11T1C", "TTTTTCCTAAAAAAAAAAAG")],
        "infile": "MACHDNA.INP", "outfile": "MACHDNA.OUT",
        "config": "[0-2] 20\n[3-5] 20\n[6-11] 40\n[12-14] 20\n",
    },
    {
        "slug": "hsg2024_2025_b3_dayden",
        "year": "2024–2025",
        "title": "Bài 3. Dây đèn (2024–2025)",
        "desc": (
            "Để trang trí Tết, Nam treo một dây gồm `N` bóng đèn được đánh số từ `1` đến `N`, từ trái sang phải. "
            "Mỗi bóng đèn có hai màu vàng hoặc đỏ. Dây đèn nhận một mã lệnh với tham số là số tự nhiên `X`: khi đó "
            "bóng đèn thứ `X` và tất cả các bóng đèn cách bóng đèn thứ `X` không quá `K` vị trí sẽ đổi màu "
            "(vàng thành đỏ hoặc đỏ thành vàng). Ban đầu tất cả bóng đèn đều màu vàng.\n\n"
            "Chương trình điều khiển có `M` dòng lệnh, dòng thứ `i` có tham số `X_i`. Sau khi thực hiện lần lượt các lệnh, "
            "cần trả lời `Q` câu hỏi: bóng đèn ở vị trí `P_i` có màu gì?"
        ),
        "inp": (
            "Tệp văn bản **DAYDEN.INP**:\n"
            "- Dòng đầu tiên gồm bốn số nguyên dương `N, M, Q, K` (`1 ≤ N ≤ 10^9`; `1 ≤ M ≤ 10^5`; `1 ≤ Q ≤ 10^5`; `0 ≤ K ≤ N`);\n"
            "- Dòng thứ hai gồm `M` số nguyên dương `X_1, X_2, ..., X_M` (`1 ≤ X_i ≤ N`);\n"
            "- Dòng thứ ba gồm `Q` số nguyên dương `P_1, P_2, ..., P_Q` (`1 ≤ P_i ≤ N`)."
        ),
        "out": (
            "Tệp văn bản **DAYDEN.OUT** gồm `Q` dòng, dòng thứ `i` ghi `V` nếu bóng đèn tại vị trí `P_i` có màu vàng, "
            "ghi `D` nếu có màu đỏ."
        ),
        "constraints": (
            "- `1 ≤ N ≤ 10^9`, `1 ≤ M, Q ≤ 10^5`, `0 ≤ K ≤ N`;\n"
            "- Có 60% số test: `N, M, Q ≤ 10^3`; 20% số test khác: `N, M ≤ 10^5`; "
            "20% số test còn lại không có ràng buộc gì thêm."
        ),
        "samples": [("7 2 4 1\n3 5\n2 7 4 5", "D\nV\nV\nD")],
        "infile": "DAYDEN.INP", "outfile": "DAYDEN.OUT",
        "config": "[0-8] 60\n[9-11] 20\n[12-14] 20\n",
    },
    {
        "slug": "hsg2024_2025_b4_trochoi",
        "year": "2024–2025",
        "title": "Bài 4. Trò chơi (2024–2025)",
        "desc": (
            "Cho bảng vuông kích thước `N × N` (`N` là số lẻ). Ban đầu các số từ `1` đến `N^2` được ghi vào bảng "
            "lần lượt từ trái sang phải, từ trên xuống dưới (hàng đầu chứa `1, 2, ..., N`, hàng thứ hai chứa "
            "`N+1, ..., 2N`, ...).\n\n"
            "Có `Q` lượt chơi, mỗi lượt cho bộ ba số nguyên `P, X, Y` (`1 ≤ P ≤ N^2`, `1 ≤ X, Y ≤ N`). Người chơi cần "
            "đưa số `P` đến vị trí hàng `X`, cột `Y` với số lần dịch bảng nhỏ nhất:\n"
            "- Dịch các số trên hàng đang chứa số `P` sang phải hoặc sang trái một ô theo vòng tròn cho đến khi "
            "số `P` nằm trên cột `Y`;\n"
            "- Dịch các số trên cột `Y` lên trên hoặc xuống dưới một ô theo vòng tròn cho đến khi số `P` nằm trên hàng `X`.\n"
            "Mỗi lần dịch một hàng hoặc một cột như vậy được tính là một lần dịch bảng. Bảng ở đầu lượt chơi sau "
            "chính là bảng ở cuối lượt chơi trước."
        ),
        "inp": (
            "Tệp văn bản **TROCHOI.INP**:\n"
            "- Dòng đầu tiên chứa hai số nguyên dương `N, Q` (`1 ≤ N < 30000`, `N` lẻ; `1 ≤ Q ≤ 2000`);\n"
            "- `Q` dòng sau, mỗi dòng chứa ba số nguyên dương `P, X, Y` (`1 ≤ P ≤ N^2`; `1 ≤ X, Y ≤ N`)."
        ),
        "out": "Tệp văn bản **TROCHOI.OUT** gồm `Q` dòng, dòng thứ `i` là số lần dịch bảng nhỏ nhất cho lượt chơi thứ `i`.",
        "constraints": (
            "- `1 ≤ N < 30000`, `N` lẻ; `1 ≤ Q ≤ 2000`;\n"
            "- Có 40% số test: `N < 100`, `Q ≤ 100`; 40% số test khác: `N < 1500`, `Q ≤ 1500`; "
            "20% số test còn lại không có ràng buộc gì thêm."
        ),
        "samples": [("5 3\n17 2 5\n5 4 2\n18 1 1", "4\n2\n4")],
        "infile": "TROCHOI.INP", "outfile": "TROCHOI.OUT",
        "config": "[0-5] 40\n[6-11] 40\n[12-14] 20\n",
    },
    {
        "slug": "hsg2024_2025_b5_muahang",
        "year": "2024–2025",
        "title": "Bài 5. Mua hàng (2024–2025)",
        "desc": (
            "An đi mua `M` sản phẩm khác nhau, các sản phẩm được đánh số từ `1` đến `M`. Ở chợ có `N` quầy hàng xếp "
            "thành hàng ngang được đánh số từ `1` đến `N`, từ trái sang phải. Quầy thứ `i` chỉ bán một loại sản phẩm "
            "duy nhất là `A_i`, và mỗi sản phẩm từ `1` đến `M` luôn có ít nhất một quầy bán. Thời gian mua sản phẩm tại "
            "quầy thứ `i` là `T_i` phút. Thời gian di chuyển giữa hai quầy liền kề là 1 phút.\n\n"
            "Yêu cầu: Tìm cách mua đủ `M` sản phẩm theo đúng thứ tự `1, 2, ..., M` (có thể bắt đầu tại một quầy bất kì "
            "bán sản phẩm 1) sao cho tổng thời gian từ lúc bắt đầu mua sản phẩm 1 đến khi mua xong sản phẩm `M` là nhỏ nhất."
        ),
        "inp": (
            "Tệp văn bản **MUAHANG.INP**:\n"
            "- Dòng đầu tiên chứa hai số nguyên dương `N, M` (`1 ≤ M ≤ N ≤ 10^5`);\n"
            "- Dòng thứ hai chứa `N` số nguyên dương `A_1, A_2, ..., A_N` (`1 ≤ A_i ≤ M`);\n"
            "- Dòng thứ ba chứa `N` số nguyên dương `T_1, T_2, ..., T_N` (`1 ≤ T_i ≤ 10^9`)."
        ),
        "out": "Tệp văn bản **MUAHANG.OUT** ghi một số nguyên duy nhất là tổng thời gian nhỏ nhất tìm được.",
        "constraints": (
            "- `1 ≤ M ≤ N ≤ 10^5`, `1 ≤ A_i ≤ M`, `1 ≤ T_i ≤ 10^9`;\n"
            "- Có 10% số test: `M = 1`; 30% số test khác: `M = N`; 30% số test khác: `N ≤ 2000`; "
            "30% số test còn lại không có ràng buộc gì thêm."
        ),
        "samples": [("5 2\n1 2 1 1 2\n5 10 6 8 3", "11")],
        "infile": "MUAHANG.INP", "outfile": "MUAHANG.OUT",
        "config": "[0-1] 10\n[2-4] 30\n[5-8] 30\n[9-14] 30\n",
    },
]

assert len(PROBLEMS) == 40, len(PROBLEMS)
