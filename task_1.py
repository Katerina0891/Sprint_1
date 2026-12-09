time_string = '1h 45m,360s,25m,30m 120s,2h 60s'

total_minutes = 0

for value in time_string.replace(',', ' ').split():
    if 'h' in value:
        total_minutes += int(value.replace('h', '')) * 60
    elif 'm' in value:
        total_minutes += int(value.replace('m', ''))
    elif 's' in value:
        total_minutes += int(value.replace('s', '')) // 60

print(total_minutes)