#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Meta cho 11 bai contest [BDDTCL] Mang 2 chieu (theo PDF VNOJ cvahn_mang2c_dd)."""

PROBLEMS = [
    {
        "slug": "swap_rows",
        "title": "Đổi chỗ dòng",
        "desc": (
            "Cho bảng số nguyên `A` kích thước `m × n` (`1 < m, n ≤ 1000`), các phần tử là số nguyên "
            "không vượt quá `10^5`. Cho hai số `k, l` (`1 ≤ k, l ≤ m`, `k ≠ l`), hãy đổi chỗ dòng `k` "
            "và dòng `l` trong bảng `A` cho nhau."
        ),
        "inp": (
            "- Dòng đầu là bốn số `m, n, k, l`;\n"
            "- `m` dòng tiếp theo là bảng `A`."
        ),
        "out": "Bảng `A` đã được đổi chỗ theo yêu cầu.",
        "constraints": (
            "- `1 < m, n ≤ 1000`.\n"
            "- `0 ≤ A_ij ≤ 10^5`.\n"
            "- `1 ≤ k, l ≤ m`, `k ≠ l`."
        ),
        "samples": [("4 3 2 4\n4 5 2\n6 4 6\n8 5 3\n5 6 7", "4 5 2\n5 6 7\n8 5 3\n6 4 6")],
        "time_limit": 1,
    },
    {
        "slug": "football",
        "title": "Kết quả bóng đá",
        "desc": (
            "Bảng kết quả của một giải vô địch bóng đá thi đấu 1 lượt trận được cho bởi ma trận vuông "
            "cấp `n` (`1 < n < 100`), trong đó tất cả các phần tử thuộc đường chéo chính bằng `0`, các "
            "phần tử khác bằng `3`, `1` hoặc `0` (đó là số điểm của trận đấu: `3` - thắng, `1` - hoà, "
            "`0` - thua). Dòng thứ `i` là kết quả thi đấu của đội thứ `i`.\n\n"
            "a. In ra các đội có tổng điểm lớn nhất với các thông tin: số thứ tự đội, tổng số điểm, số "
            "trận thắng, số trận hoà và số trận thua.\n\n"
            "b. In ra thứ tự các đội có số trận thắng nhiều hơn số trận thua. Nếu không có in ra số `0`.\n\n"
            "c. In ra thứ tự các đội không thua trận nào. Nếu không có in ra số `0`."
        ),
        "inp": (
            "- Dòng đầu là số `n`;\n"
            "- `n` dòng tiếp theo là bảng kết quả bóng đá."
        ),
        "out": (
            "- Dòng đầu (phần a): với mỗi đội có tổng điểm lớn nhất, in trên một dòng gồm 5 số: số thứ "
            "tự đội, tổng điểm, số trận thắng, số trận hoà, số trận thua (theo thứ tự đội tăng dần).\n"
            "- Dòng tiếp theo (phần b): chỉ số các đội có số trận thắng nhiều hơn số trận thua, cách nhau "
            "bởi dấu cách; nếu không có in `0`.\n"
            "- Dòng cuối (phần c): chỉ số các đội không thua trận nào, cách nhau bởi dấu cách; nếu không "
            "có in `0`."
        ),
        "constraints": (
            "- `1 < n < 100`.\n"
            "- `A_ii = 0`; `A_ij ∈ {0, 1, 3}` với `i ≠ j`."
        ),
        "samples": [(
            "5\n0 1 0 0 0\n1 0 1 3 3\n3 1 0 1 0\n3 0 1 0 0\n3 0 3 3 0",
            "5 9 3 0 1\n2 5\n2",
        )],
        "time_limit": 1,
    },
    {
        "slug": "pascal",
        "title": "Tam giác Pascal",
        "desc": (
            "Cho số nguyên dương `n` (`n ≤ 100`).\n\n"
            "Yêu cầu: In ra hệ số của biểu thức `(a + b)^n` được gọi là tam giác Pascal."
        ),
        "inp": "Một dòng duy nhất chứa số `n`.",
        "out": (
            "Gồm `n + 1` dòng, mỗi dòng ghi các hệ số của biểu thức `(a + b)^i`, với `i = 0..n`, "
            "mỗi số cách nhau một dấu cách."
        ),
        "constraints": "- `1 ≤ n ≤ 100`.",
        "samples": [("5", "1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n1 5 10 10 5 1")],
        "time_limit": 1,
    },
    {
        "slug": "col_max_min",
        "title": "Max Min",
        "desc": (
            "Cho bảng `A` kích thước `m × n` (`1 < m, n ≤ 1000`), các phần tử là số nguyên có giá trị "
            "tuyệt đối không vượt quá `10^5`. Mỗi cột của bảng có một giá trị lớn nhất. Hãy tìm các cột "
            "mà giá trị lớn nhất của cột là nhỏ nhất."
        ),
        "inp": (
            "- Dòng đầu là hai số `m, n`;\n"
            "- `m` dòng tiếp theo là bảng `A`."
        ),
        "out": "Thứ tự các cột theo yêu cầu trên (đánh số từ 1), mỗi số cách nhau một dấu cách.",
        "constraints": (
            "- `1 < m, n ≤ 1000`.\n"
            "- `|A_ij| ≤ 10^5`."
        ),
        "samples": [("4 3\n4 5 2\n6 4 6\n8 5 3\n5 6 7", "2")],
        "time_limit": 1,
    },
    {
        "slug": "row_sum_max",
        "title": "Tổng và Max",
        "desc": (
            "Cho bảng `A` kích thước `m × n` (`1 < m, n ≤ 1000`), các phần tử là số nguyên có giá trị "
            "tuyệt đối không vượt quá `10^5`.\n\n"
            "a. In ra bảng `B = (b_i)` trong đó `b[i]` là tổng của dòng `i` trong bảng `A`.\n\n"
            "b. In ra bảng `C = (c_i)` trong đó `c[i]` là giá trị lớn nhất của dòng `i` trong bảng `A`."
        ),
        "inp": (
            "- Dòng đầu là hai số `m, n`;\n"
            "- `m` dòng tiếp theo là bảng `A`."
        ),
        "out": (
            "- Dòng đầu là câu trả lời của phần a;\n"
            "- Dòng thứ hai là câu trả lời của phần b."
        ),
        "constraints": (
            "- `1 < m, n ≤ 1000`.\n"
            "- `|A_ij| ≤ 10^5`."
        ),
        "samples": [(
            "4 3\n-8 0 2\n-7 -6 -3\n-2 -2 6\n5 -3 -5",
            "-6 -16 2 -3\n2 -3 6 5",
        )],
        "time_limit": 1,
    },
    {
        "slug": "max_submatrix_fixed",
        "title": "Ma trận Max",
        "desc": (
            "Cho bảng `A` gồm `m` dòng, `n` cột (`1 < m, n ≤ 100`), các phần tử là số nguyên có giá trị "
            "tuyệt đối không vượt quá `10^5`. Cho hai số nguyên `m1, n1` (`1 < m1 < m`, `1 < n1 < n`). "
            "Hãy tìm ma trận con cấp `m1 × n1` có tổng lớn nhất."
        ),
        "inp": (
            "- Dòng đầu là bốn số `m, n, m1, n1`;\n"
            "- `m` dòng tiếp theo là ma trận `A`."
        ),
        "out": (
            "- Dòng đầu là giá trị lớn nhất của ma trận con;\n"
            "- Dòng thứ hai là chỉ số dòng, chỉ số cột của ma trận con có tổng đạt giá trị lớn nhất; nếu "
            "có nhiều ma trận con thỏa mãn yêu cầu thì chỉ ra ma trận con có chỉ số dòng, cột nhỏ nhất."
        ),
        "constraints": (
            "- `1 < m, n ≤ 100`.\n"
            "- `1 < m1 < m`, `1 < n1 < n`.\n"
            "- `|A_ij| ≤ 10^5`."
        ),
        "samples": [(
            "3 4 2 2\n2 -10 -7 1\n4 -1 3 -5\n9 -3 0 7",
            "9\n2 1",
        )],
        "time_limit": 1,
    },
    {
        "slug": "saddle",
        "title": "Điểm yên ngựa",
        "desc": (
            "Trên ma trận `A` kích thước `m × n` (`1 < m, n ≤ 1000`), các phần tử là số nguyên có giá trị "
            "tuyệt đối không vượt quá `10^5`. Người ta gọi “điểm yên ngựa” trên ma trận `A` là điểm "
            "`a[i][j]` thoả mãn:\n\n"
            "- Trên dòng `i` thì `a[i][j]` là giá trị lớn nhất.\n"
            "- Trên cột `j` thì `a[i][j]` là giá trị nhỏ nhất.\n\n"
            "Hãy tìm xem trên ma trận `A` có điểm yên ngựa hay không, nếu có hãy thông báo ra vị trí "
            "dòng, cột của nó."
        ),
        "inp": (
            "- Dòng đầu là hai số `m, n`;\n"
            "- `m` dòng tiếp theo là ma trận `A`."
        ),
        "out": (
            "Mỗi điểm yên ngựa in trên một dòng gồm hai số `i j` là chỉ số dòng, cột (đánh số từ 1) theo "
            "thứ tự tăng dần của dòng và cột; nếu không có điểm yên ngựa nào thì in ra số `0`."
        ),
        "constraints": (
            "- `1 < m, n ≤ 1000`.\n"
            "- `|A_ij| ≤ 10^5`."
        ),
        "samples": [(
            "3 4\n2 -10 -7 1\n4 -1 3 -5\n9 -3 0 7",
            "1 1",
        )],
        "time_limit": 1,
    },
    {
        "slug": "lat_gach",
        "title": "Lát gạch",
        "desc": (
            "Có một loại gạch men hình vuông, mỗi viên được chia thành hai nửa bằng nhau: một nửa tráng "
            "men trắng, một nửa tráng men đen. Người ta lát các viên gạch lên một nền hình chữ nhật gồm "
            "`m` hàng, `n` cột. Mỗi viên khi lát được mã hoá bởi một số từ `0` đến `3` tuỳ theo cách đặt "
            "viên gạch:\n\n"
            "- Kiểu `0`: nửa đen ở phía trên bên phải (trên đường chéo chính).\n"
            "- Kiểu `1`: nửa đen ở phía dưới bên trái (dưới đường chéo chính).\n"
            "- Kiểu `2`: nửa đen ở phía trên bên trái (trên đường chéo phụ).\n"
            "- Kiểu `3`: nửa đen ở phía dưới bên phải (dưới đường chéo phụ).\n\n"
            "Công nhân thi công dựa vào bảng thiết kế cho biết kiểu gạch tại mỗi ô.\n\n"
            "Yêu cầu: Khi đọc một bản thiết kế cho trước, hãy tính xem cần bao nhiêu viên gạch cho mỗi "
            "loại."
        ),
        "inp": (
            "Tệp văn bản **LATGACH.INP**:\n"
            "- Dòng đầu gồm hai số nguyên dương `m, n`;\n"
            "- `m` dòng tiếp theo, mỗi dòng gồm `n` số nguyên trong `{0, 1, 2, 3}` là bảng thiết kế, "
            "các số cách nhau ít nhất một dấu cách."
        ),
        "out": (
            "Tệp văn bản **LATGACH.OUT**: gồm một dòng chứa 4 số nguyên lần lượt là số viên gạch cần "
            "dùng cho các kiểu `0`, `1`, `2`, `3`."
        ),
        "constraints": (
            "- `1 ≤ m, n ≤ 1000`.\n"
            "- Mỗi ô của bảng thiết kế là một số trong `{0, 1, 2, 3}`."
        ),
        "samples": [(
            "4 5\n3 1 1 3 1\n0 2 3 2 2\n2 0 2 0 1\n1 3 1 3 1",
            "3 7 5 5",
        )],
        "time_limit": 1,
        "infile": "LATGACH.INP",
        "outfile": "LATGACH.OUT",
    },
    {
        "slug": "symmetric_submatrix",
        "title": "Ma trận con đối xứng",
        "desc": (
            "Cho ma trận vuông `A` kích thước `N × N` (`1 ≤ N ≤ 100`) chứa các số nguyên. Hãy tìm một "
            "ma trận vuông đối xứng có kích thước lớn nhất `B` trong `A` theo nghĩa các phần tử đối xứng "
            "qua đường chéo chính của `B` thì bằng nhau."
        ),
        "inp": (
            "- Dòng đầu là số `N`;\n"
            "- `N` dòng tiếp theo là các giá trị biểu diễn ma trận."
        ),
        "out": (
            "Gồm 1 dòng chứa ba số `i, j, d` cách nhau ít nhất một khoảng trắng, trong đó `i, j` cho "
            "biết vị trí dòng, cột đầu tiên của ma trận `B` cần tìm trong ma trận `A`, `d` cho biết số "
            "phần tử trên một dòng của `B`. Nếu có nhiều ma trận cùng kích thước lớn nhất, chọn ma trận "
            "có chỉ số dòng nhỏ nhất, sau đó chỉ số cột nhỏ nhất."
        ),
        "constraints": (
            "- `1 ≤ N ≤ 100`.\n"
            "- Các phần tử của ma trận là số nguyên."
        ),
        "samples": [(
            "4\n7 6 8 9\n1 2 3 0\n2 4 5 7\n3 5 6 9",
            "2 1 3",
        )],
        "time_limit": 1,
    },
    {
        "slug": "caro",
        "title": "Bàn cờ Carô",
        "desc": (
            "Cho một bàn cờ hình vuông kích thước `N × N` (`2 ≤ N ≤ 100`), trên đó cho trước một số quân "
            "cờ. Yêu cầu viết chương trình tính số quân cờ liên tiếp nhau lớn nhất nằm trên đường thẳng "
            "trên bàn cờ. Đường thẳng ở đây có thể là đường thẳng đứng, đường nằm ngang hay đường chéo."
        ),
        "inp": (
            "- Dòng đầu là số `N`;\n"
            "- `N` dòng tiếp theo, mỗi dòng là một xâu nhị phân có độ dài `N`, trong đó vị trí quân cờ "
            "ứng với số `1`, các ô trống ứng với số `0`."
        ),
        "out": "Chỉ gồm một số `m` là số quân cờ liên tục lớn nhất nằm trên một đường thẳng.",
        "constraints": "- `2 ≤ N ≤ 100`.",
        "samples": [(
            "10\n0101010000\n1001100101\n1010001111\n0001010000\n0010000000\n0101000101\n1001100000\n0100011010\n1001100000\n0100011010",
            "4",
        )],
        "time_limit": 1,
    },
    {
        "slug": "max_rect_sum",
        "title": "Ma trận con có tổng lớn nhất",
        "desc": (
            "Cho một bảng kích thước `N × N` (`N ≤ 100`) gồm các số nguyên 2 byte. Tìm một hình chữ nhật "
            "con có tổng lớn nhất. Các hình chữ nhật con có kích thước `K × L` với `1 ≤ K, L ≤ N`."
        ),
        "inp": (
            "- Dòng đầu là số dương `N`;\n"
            "- `N` dòng tiếp theo, mỗi dòng thứ `i` gồm `N` số nguyên, mỗi số cách nhau ít nhất một dấu cách."
        ),
        "out": (
            "Dòng đầu gồm 4 số nguyên dương là dòng, cột, chiều cao, độ rộng của hình chữ nhật có tổng "
            "lớn nhất; dòng thứ hai là giá trị tổng của hình chữ nhật (nếu có nhiều tổng lớn nhất thì lấy "
            "hình có chỉ số dòng, cột nhỏ nhất tìm được; nếu vẫn trùng thì chọn chiều cao nhỏ hơn, rồi "
            "chiều rộng nhỏ hơn)."
        ),
        "constraints": (
            "- `1 ≤ N ≤ 100`.\n"
            "- Các phần tử là số nguyên 2 byte."
        ),
        "samples": [(
            "4\n0 -2 -7 0\n9 2 -6 2\n-4 1 -4 1\n-1 8 0 -2",
            "2 1 3 2\n15",
        )],
        "time_limit": 1,
    },
]
