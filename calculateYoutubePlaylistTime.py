def time_to_seconds(t):
    m, s = map(int, t.split(":"))
    return m * 60 + s

print("Enter time in minute:sec format (e.g., 2:35)")
print("Press ENTER without input to stop.\n")

total_seconds = 0
count = 0

while True:
    t = input(f"Time {count+1}: ")
    
    if t == "":
        break

    total_seconds += time_to_seconds(t)
    count += 1

# Convert total seconds to hour:min:sec
hours = total_seconds // 3600
remaining = total_seconds % 3600
minutes = remaining // 60
seconds = remaining % 60

print(f"\nTotal {count} times sum = {hours:02d}:{minutes:02d}:{seconds:02d}")