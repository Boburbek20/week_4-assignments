def calculate_calories_burned(exercise_type, duration_minutes,intensity):
    if exercise_type == "Cardio":
        if intensity == 'low':
            intensity = 8
        elif intensity == 'medium':
            intensity = 12
        elif intensity == 'high':
            intensity = 16
    elif exercise_type == 'Strength':
        if intensity == 'low':
             intensity = 6
        elif intensity == 'medium':
            intensity = 9
        elif intensity == 'high':
            intensity = 12
    elif exercise_type == "Flexibility":
        if intensity == 'low':
            intensity = 3
        elif intensity == 'medium':
            intensity = 5
        elif intensity == 'high':
            intensity = 7
    total_calories = intensity * duration_minutes
    return total_calories
def calculate_heart_rate_zone(age, resting_hr, exercise_hr):
    max_h = 220 - age
    heart_rate_reserve = max_h - resting_hr
    intensity_percent = (exercise_hr - resting_hr)/heart_rate_reserve*100
    return intensity_percent
def determine_training_zone(intensity_percent):
    if intensity_percent < 50:
        return 'Warm-Up Zone'
    elif intensity_percent < 60:
        return 'Fat Burn Rate'
    elif intensity_percent < 70:
        return 'Cardio Zone'
    elif intensity_percent < 85:
        return 'Performance Zone'
    else:
        return 'Maximum Effort Zone'


def calculate_workout_score(calories, duration, zone_multiplier):
    base__sc = calories * 0.1 + duration * 2
    if zone_multiplier == 'Warm-Up Zone':
        zone_multiplier= 0.5
    elif zone_multiplier == 'Fat Burn Rate':
        zone_multiplier= 1.0
    elif zone_multiplier == 'Cardio Zone':
        zone_multiplier= 1.2
    elif zone_multiplier == 'Performance Zone':
        zone_multiplier= 1.5
    elif zone_multiplier == 'Maximum Effort Zone':
        zone_multiplier= 1.8
    else:
        return 'Enter the right zone'
    final_score = base__sc * zone_multiplier
    return round(final_score,1)

def needs_rest_day(consecutive_days, total_minutes, avg_intensity):
    if consecutive_days >= 6:
        return "Yes"
    elif total_minutes > 450 and avg_intensity > 70:
        return "Yes"
    elif consecutive_days >= 4 and avg_intensity > 80:
        return "Yes"
    else:
        return "No"
        
def generate_workout_report(name, exercise_type, duration, intensity, age, resting_hr, exercise_hr, consecutive_days):
    calories = calculate_calories_burned(exercise_type, duration,intensity)
    intensity_percent=calculate_heart_rate_zone(age, resting_hr, exercise_hr)
    zone = determine_training_zone(intensity_percent)
    workout_score = calculate_workout_score(calories, duration, zone)
    needs_rest = needs_rest_day(consecutive_days, duration, intensity_percent)
    print("========================================")
    print(f"Workout Report for {name}")
    print("----------------------------------------")
    print(f"Exercise Type: {exercise_type}")
    print(f"Duration: {duration} minutes")
    print(f"Intensity Level: {intensity}")
    print(f"Calories Burned: {calories}")
    print("Heart Rate Analysis:")
    print(f"   Age: {age}, Resting HR: {resting_hr}, Exercise HR: {exercise_hr}")
    print(f"   Intensity: {intensity_percent:.1f}%")
    print(f"   Training Zone: {zone}")
    print(f"Workout Score: {workout_score}")
    print(f"Consecutive Training Days: {consecutive_days}")
    print(f"Rest Day Recommended: {needs_rest}\n")




print("FITNESS PERFORMANCE TRACKER")
generate_workout_report("Alex", "Cardio", 45 , "high", 28, 65, 155, 3)
generate_workout_report("Jordan","Strength", 60, "medium", 35, 70, 140, 5)
generate_workout_report("Casey" ,"Flexibility" , 30 ,"low" ,42 ,68 ,95 ,7)

