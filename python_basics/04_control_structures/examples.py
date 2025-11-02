"""
Modul 4: Contoh Control Structures
==================================

File ini berisi contoh-contoh penggunaan control structures dalam Python.
"""

print("=== MODUL 4: CONTROL STRUCTURES ===\n")

# 1. BASIC IF STATEMENT
print("1. BASIC IF STATEMENT")
print("-" * 21)

umur = 18
print(f"Umur: {umur}")

if umur >= 18:
    print("✅ Anda sudah dewasa")

if umur < 18:
    print("❌ Anda masih di bawah umur")

# 2. IF-ELSE STATEMENT
print("\n2. IF-ELSE STATEMENT")
print("-" * 20)

nilai = 75
print(f"Nilai: {nilai}")

if nilai >= 70:
    print("✅ Lulus")
else:
    print("❌ Tidak lulus")

# 3. IF-ELIF-ELSE STATEMENT
print("\n3. IF-ELIF-ELSE STATEMENT")
print("-" * 26)

skor = 85
print(f"Skor: {skor}")

if skor >= 90:
    grade = "A"
elif skor >= 80:
    grade = "B"
elif skor >= 70:
    grade = "C"
elif skor >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")

# 4. LOGICAL OPERATORS IN CONDITIONS
print("\n4. LOGICAL OPERATORS IN CONDITIONS")
print("-" * 35)

umur_user = 20
nilai_user = 85

print(f"Umur: {umur_user}, Nilai: {nilai_user}")

# AND operator
if umur_user >= 18 and nilai_user >= 80:
    print("✅ Memenuhi syarat kuliah")

# OR operator  
if umur_user < 17 or nilai_user < 60:
    print("❌ Tidak memenuhi syarat")
else:
    print("✅ Memenuhi syarat minimum")

# NOT operator
is_weekend = False
if not is_weekend:
    print("📚 Hari kerja - waktunya belajar!")

# 5. NESTED CONDITIONS
print("\n5. NESTED CONDITIONS")
print("-" * 20)

cuaca = "cerah"
suhu = 25

print(f"Cuaca: {cuaca}, Suhu: {suhu}°C")

if cuaca == "cerah":
    if suhu > 20:
        if suhu < 30:
            print("🌞 Cuaca sempurna untuk piknik!")
        else:
            print("☀️ Cerah tapi terlalu panas")
    else:
        print("❄️ Cerah tapi dingin")
elif cuaca == "hujan":
    print("🌧️ Lebih baik di dalam ruangan")
else:
    print("🌫️ Cuaca tidak menentu")

# 6. COMPARISON CHAINING
print("\n6. COMPARISON CHAINING")
print("-" * 22)

test_score = 85
print(f"Test score: {test_score}")

# Chaining comparisons
if 80 <= test_score <= 90:
    print("✅ Skor dalam rentang yang baik")

if 0 <= test_score <= 100:
    print("✅ Skor valid")

age = 25
if 18 <= age <= 65:
    print("✅ Usia produktif")

# 7. TERNARY OPERATOR
print("\n7. TERNARY OPERATOR")
print("-" * 19)

umur_ternary = 20
status = "dewasa" if umur_ternary >= 18 else "anak-anak"
print(f"Umur: {umur_ternary} -> Status: {status}")

# Multiple ternary
nilai_ternary = 85
grade_ternary = "A" if nilai_ternary >= 90 else "B" if nilai_ternary >= 80 else "C"
print(f"Nilai: {nilai_ternary} -> Grade: {grade_ternary}")

# Ternary untuk assignment
is_student = True
discount = 0.2 if is_student else 0.0
print(f"Student: {is_student} -> Discount: {discount*100}%")

# 8. MEMBERSHIP OPERATORS
print("\n8. MEMBERSHIP OPERATORS")
print("-" * 23)

allowed_users = ["admin", "user1", "user2", "guest"]
current_user = "admin"

print(f"Allowed users: {allowed_users}")
print(f"Current user: {current_user}")

if current_user in allowed_users:
    print("✅ Access granted")
else:
    print("❌ Access denied")

# String membership
email = "user@example.com"
if "@" in email and "." in email:
    print(f"✅ {email} looks like a valid email")

# 9. COMPLEX CONDITIONS
print("\n9. COMPLEX CONDITIONS")
print("-" * 20)

# User authentication system
username = "admin"
password = "secret123"
is_active = True
login_attempts = 2

print(f"Username: {username}")
print(f"Password: {'*' * len(password)}")
print(f"Active: {is_active}")
print(f"Login attempts: {login_attempts}")

if username == "admin" and password == "secret123":
    if is_active:
        if login_attempts < 3:
            print("✅ Login successful!")
        else:
            print("❌ Account locked due to too many attempts")
    else:
        print("❌ Account is inactive")
else:
    print("❌ Invalid credentials")

# 10. PRACTICAL EXAMPLES
print("\n10. PRACTICAL EXAMPLES")
print("-" * 22)

# Grade calculator with conditions
def calculate_grade(written_exam, practical_exam, attendance):
    print(f"Written: {written_exam}, Practical: {practical_exam}, Attendance: {attendance}%")
    
    # Check attendance requirement
    if attendance < 75:
        return "F (Attendance below 75%)"
    
    # Calculate average
    average = (written_exam + practical_exam) / 2
    
    # Determine grade
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"
    
    return f"{grade} (Average: {average})"

# Test students
students = [
    ("Alice", 85, 90, 85),
    ("Bob", 75, 80, 70),
    ("Charlie", 95, 85, 90),
    ("Diana", 60, 65, 80)
]

print("Grade Calculator Results:")
for name, written, practical, attendance in students:
    grade = calculate_grade(written, practical, attendance)
    print(f"{name}: {grade}")

# Traffic light system
def traffic_light_action(light_color, speed_kmh):
    print(f"Traffic light: {light_color}, Speed: {speed_kmh} km/h")
    
    if light_color == "red":
        return "🛑 STOP immediately!"
    elif light_color == "yellow":
        if speed_kmh > 30:
            return "⚠️ Proceed with caution (too fast to stop safely)"
        else:
            return "🟡 Prepare to stop"
    elif light_color == "green":
        if speed_kmh <= 50:
            return "✅ Go (safe speed)"
        else:
            return "⚠️ Go but reduce speed"
    else:
        return "❓ Unknown signal - proceed with extreme caution"

# Test traffic scenarios
traffic_scenarios = [
    ("red", 40),
    ("yellow", 25),
    ("yellow", 45),
    ("green", 30),
    ("green", 70)
]

print("\nTraffic Light System:")
for color, speed in traffic_scenarios:
    action = traffic_light_action(color, speed)
    print(f"  {action}")

print("\n" + "="*50)
print("✅ Contoh control structures selesai!")
print("Lanjutkan ke exercises.py untuk latihan.")
print("="*50)