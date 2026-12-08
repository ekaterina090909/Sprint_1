time = '1h 45m,360s,25m,30m 120s,2h 60s'
final_time = 0

time_values = time.split(',')

for value in time_values:
    parts = value.split()

    for part in parts:
        if 'h' in part:
            hours = int(part.replace('h', ''))
            final_time += hours * 60
        elif 'm' in part:
            minutes = int(part.replace('m', ''))
            final_time += minutes
        elif 's' in part:
            seconds = int(part.replace('s', ''))
            final_time += seconds // 60

print(final_time)