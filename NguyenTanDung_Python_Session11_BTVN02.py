""" 
    Phân tích lỗi:
        Dictionary employee có các key sau:
            + Employe_id
            + Full_name
            + Department
            + Status
        + Dòng này gây lỗi :
            employee_id = employee[0]
            => Là vì không biết lấy key không có trong dict nên gây lỗi !
            => Dictionary không truy cập phần tử bằng index giống list mà 
            sẽ truy cập theo giá trị key - value 
            + Muốn lấy mã nhân viên "NV001" 
            => Ta cần viết lệnh như sau :
                + employee_id = employee["employee_id"]
        + Dòng này gây lỗi:
            full_name = employee["name"]
            => Là vì dòng này không biết lấy name là gì tring dictionary
            => Dẫn đến lỗi chương trình
            + Key đúng dùng để lấy họ và tên là "Full_name"
        + Dòng này gây lỗi:
            employee["employee_status"] = "official"
            => Vì dòng này cập nhập sai key của trạng thái
            => nên dòng này thay vì cập nhật sẽ tạo ra phần tử mới trong dictionary đó
        + Dòng này gấy lỗi:
            employee.append("base_salary", 15.000.000)
            => Dictionary không có phược thức append() 
            => Từ đó báo lỗi không có phương thức thuộc về Dict
            => Muốn thêm lượng cơ bản base_salary = 1500000
            ta chỉ cần lệnh như này 
            employee["base_salary"] = 15000000
        + Dòng này gây lỗi:
            del employee["team"]
            => Tại vì không có key nào là "Team" dẫn đến sai và lỗi
            => Muốn xóa thông tin phòng ban ta phải xóa với key là "Department"
        SỬA LỖI
"""
# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee.get("employee_id")

# Lấy họ tên nhân viên
full_name = employee.get("full_name")

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000


# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)
 