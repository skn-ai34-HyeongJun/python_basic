def record_attendance(name, time) :
    return f"{name}님이 {time}에 출근했습니다."

def record_leave(name, time) :
    return f"{name}님이 {time}에 퇴근했습니다." 

at1 = record_attendance('카피바라', '9:00')
at2 = record_leave('카피바라', '6:00' )