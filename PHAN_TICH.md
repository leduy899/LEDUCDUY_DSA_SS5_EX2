# Phan tich va thiet ke: tiet kiem tich luy Techcombank

## 1. Input / Output

| Chuc nang | Du lieu vao | Ket qua khi hop le | Ket qua khi gap loi |
|---|---|---|---|
| 1. Nhap tien gui va lai suat | Chuoi tien gui va chuoi lai suat | In Da luu: gui <tien>, lai <lai>%/nam. | Tien ngoai 1.000.000-10.000.000.000 hoac lai ngoai 0-20 va hon 2 chu so thap phan: in thong bao loi tu ham parse_money hoac parse_rate |
| 2. So du sau n thang | So nguyen thang tu 1 den 600 | In Sau <n> thang: <tien> | Chua nhap du lieu: Chua nhap tien gui va lai suat (chuc nang 1). So thang ngoai khoang: Loi: So thang phai la so nguyen tu 1 den 600 |
| 3. So thang dat muc tieu | Chuoi so tien muc tieu | In Can <k> thang de dat <tien>. | Chua nhap du lieu thi bao chua nhap. Muc tieu da dat thi tra 0 thang. Lai 0 hoac so du khong tang thi bao So du khong tang, khong bao gio dat muc tieu. Qua 600 thang thi bao Can hon 600 thang de dat muc tieu |
| 4. Bang so du cuoi moi nam | So nguyen nam tu 1 den 50 | Moi dong co dang Nam <i>: <tien> | Chua nhap du lieu hoac so nam ngoai khoang thi in thong bao loi tuong ung |
| 5. Thoat | Khong can nhap them | In loi cam on va ket thuc chuong trinh | Lua chon menu sai: Lua chon khong hop le, vui long nhap so tu 1 den 5. |

## 2. Luong chuong trinh

### Chuc nang 1: Nhap tien gui va lai suat

1. Doc chuoi tien gui va chuoi lai suat.
2. Goi parse_money de kiem tra tien va chuyen thanh so nguyen.
3. Goi parse_rate de kiem tra lai suat va chuyen thanh diem co ban.
4. Neu ca hai hop le thi luu tien goc va lai suat.
5. Neu co loi thi giu nguyen du lieu cu va hien thong bao loi.

### Chuc nang 2: So du sau n thang

1. Neu chua co tien va lai suat thi thong bao chua nhap du lieu.
2. Doc so thang va kiem tra nam trong khoang 1 den 600.
3. Goi balance_after voi tien goc, lai suat va so thang.
4. In so du sau khi tinh lai nhap goc tung thang.

### Chuc nang 3: So thang dat muc tieu

1. Neu chua co tien va lai suat thi thong bao chua nhap du lieu.
2. Doc muc tieu va dung parse_money de kiem tra gia tri.
3. Neu muc tieu khong lon hon tien gui thi so thang la 0.
4. Goi months_to_reach de tim so thang toi thieu.
5. Neu loi lai khong tang hoac qua gioi han thi in thong bao loi.
6. Neu thanh cong thi in so thang va muc tieu da dinh dang.

### Chuc nang 4: Bang so du cuoi moi nam

1. Neu chua co tien va lai suat thi thong bao chua nhap du lieu.
2. Doc so nam va kiem tra nam trong khoang 1 den 50.
3. Goi yearly_table de tinh so du cuoi tung nam.
4. In tung dong theo thu tu tu nam 1 den nam da nhap.

### Chuc nang 5: Thoat

In loi cam on va ket thuc vong lap menu.

Neu lua chon khong hop le thi in thong bao loi va hien lai menu.

## 3. Ba ham de quy

| Ham | Truong hop co so | Buoc de quy | Ly do chac chan dung |
|---|---|---|---|
| balance_after | months == 0, tra ve principal | Tinh lai cua thang hien tai, cong lai vao goc, goi lai voi so thang giam mot | Moi lan goi giam months mot don vi cho den 0 |
| months_to_reach | Principal da dat muc tieu, tra ve months; lai bang 0 thi bao loi; months >= 600 thi bao loi | Cong lai vao so du va tang months len mot, sau do goi lai voi muc tieu khong doi | So thang tang dan toi muc tieu hoac gap co so lai khong tang/qua 600 thang |
| yearly_table | years == 0, tra ve danh sach rong | Goi ham de tinh bang cua cac nam truoc, sau do them so du cuoi nam hien tai vao cuoi danh sach | Moi lan goi giam years mot don vi cho den 0 |

## 4. Do sau de quy va gioi han 600 thang

Ham months_to_reach co the dat toi da khoang 600 tang loi goi vi ham kiem tra months >= 600 truoc khi goi tiep va khong cho phep vuot qua gioi han nay.

Python thong thuong gioi han khoang 1.000 tang de quy. Gioi han 600 thang giup ham luon dung truoc khi cham gan gioi han nay neu muc tieu khong the dat som.

Ngoai ra, ham kiem tra lai cua thang hien tai ngay truoc buoc de quy. Neu lai bang 0 thi ham nem ValueError va khong tiep tuc goi lai. Nhu vay chuong trinh se khong de quy vo han khi lai suat bang 0 hoac so du qua nho.
