from enum import Enum










class AttendanceStatus(str, Enum):
    PRESENT = "present"
    ABSENT = "absent"
    HALF_DAY = "half_day"
    ON_LEAVE = "on_leave"
    WORK_FROM_HOME = "work_from_home"
    HOLIDAY = "holiday"
    WEEK_OFF = "week_off"


