#......................ILS COURSES........................#
COURSES = {
    "DIGITAL_MARKETING": {
        "course_duration": "9 months",
        "level": "beginner",
        "learning_mode": "offline"
    },

    "CYBER_SECURITY": {
        "course_duration": "9 months",
        "level": "beginner",
        "learning_mode": "offline"
    },

    "DATA_ANALYSIS": {
        "course_duration": "9 months",
        "level": "beginner",
        "learning_mode": "offline"
    },

    "DATA_SCIENCE": {
        "course_duration": "9 months",
        "level": "beginner",
        "learning_mode": "offline"
    }
}

student_name=(input('enter the student name :'))
course_duration=(input('enter the course duration :')).upper

details = COURSES[course_duration]

print("Student Name:", student_name)
print("Course Duration:", details["course_duration"])
print("Level:", details["level"])
print("Learning Mode:", details["learning_mode"])



