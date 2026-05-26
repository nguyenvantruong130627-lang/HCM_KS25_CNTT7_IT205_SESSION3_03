# Mã nhân viên (Ví dụ: NV001, DEV099...)
# Họ và tên nhân viên
# Phòng ban công tác (Ví dụ: IT, Marketing, Kế toán...)

# input là id họ tên và phong ban 
# output nếu hợp lệ in phiếu ra 


for i in range(1,4): # vì lặp biết trước nên sài for 
    id = input(f'Nhập mã nhân viên thứ {i}(Ví dụ: NV001, DEV099...):').strip()    # strip để cắt khoảng trắng 
    name = input("Nhập tên nhân viên:").strip()
    department = input('Nhập phòng ban công tác(Ví dụ: IT, Marketing, Kế toán...):')

    if(id == '' or name == '' ): # check điều kiện 
        print('[CẢNH BAO] Du Liệu tên hoặc mã khong hợp lệ! Huy bo tao hồ so cho nhân viên nay.')
        print()
        continue
    # in phiếu  
    print('-' * 60)
    print("--------   Phiếu Hồ sơ điện tử     --------")
    print(f"Tên nhân viên: {name}")
    print(f'Phòng ban: {department}')
    print(f'ID: {id}')
    print('-' * 60)
    print()