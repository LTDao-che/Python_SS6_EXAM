#Câu 1
package_quantity = int(input('Nhập số lượng tồn kho của mặt hàng: '))

if package_quantity >=50:
    print("Tình trạng: Hàng đầy kho")
elif package_quantity < 10:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")
else:
    print("Tình trạng: Mức an toàn")

#Câu 2

total_error_package = 0
while True:
    print("Nhập -1 để thoát chương trình")
    choice =  int(input("Nhập số hàng bị lỗi: "))

    if choice != -1:
        total_error_package += choice
    else:
        print("Kết thúc chương trình")
        break
print(f'Tổng số hàng lỗi thu hồi trong ngày là: {total_error_package}')

#Câu 3

ton_kho = 100
while True:
    export_ton_kho = int(input("Nhập số lượng muốn xuất: "))
    
    if export_ton_kho < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif export_ton_kho > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        ton_kho -= export_ton_kho
        print("Xuất kho thành công!")
        print(f"Tồn kho còn lại: {ton_kho}")
        break

