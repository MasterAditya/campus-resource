def calculate_classroom_utilization(classrooms, courses):
    """
    Calculate utilization percentage for each classroom.
    
    Args:
        classrooms: List of Classroom objects
        courses: List of Course objects
        
    Returns:
        List of dictionaries with classroom utilization data
    """
    results = []
    
    for classroom in classrooms:
        enrolled = sum(
            course.enrolled_students
            for course in courses
            if course.classroom_id == classroom.id
        )
        utilization = (enrolled / classroom.capacity) * 100 if classroom.capacity > 0 else 0.0
        
        results.append({
            "classroom_name": classroom.name,
            "capacity": classroom.capacity,
            "enrolled": enrolled,
            "utilization": round(utilization, 2)
        })
    
    return results


def calculate_faculty_workload(faculty_list, courses):
    """
    Calculate workload for each faculty member.
    
    Args:
        faculty_list: List of Faculty objects
        courses: List of Course objects
        
    Returns:
        List of dictionaries with faculty workload data
    """
    results = []
    
    for faculty in faculty_list:
        faculty_courses = [
            course for course in courses
            if course.faculty_id == faculty.id
        ]
        course_count = len(faculty_courses)
        total_students = sum(course.enrolled_students for course in faculty_courses)
        
        results.append({
            "faculty_name": faculty.name,
            "department": faculty.department,
            "course_count": course_count,
            "total_students": total_students
        })
    
    return results


def generate_insights(utilization_data, workload_data):
    """
    Generate insights based on utilization and workload data.
    
    Args:
        utilization_data: List from calculate_classroom_utilization
        workload_data: List from calculate_faculty_workload
        
    Returns:
        List of suggestion strings
    """
    suggestions = []
    
    for data in utilization_data:
        if data["utilization"] > 80:
            suggestions.append(
                f"High Utilization: {data['classroom_name']} is at {data['utilization']}% capacity."
            )
        elif data["utilization"] < 40:
            suggestions.append(
                f"Underutilized: {data['classroom_name']} is only at {data['utilization']}% capacity."
            )
    
    for data in workload_data:
        if data["course_count"] > 3:
            suggestions.append(
                f"Overloaded Faculty: {data['faculty_name']} is teaching {data['course_count']} courses."
            )
    
    return suggestions
