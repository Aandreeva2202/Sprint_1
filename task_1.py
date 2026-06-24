s = '1h 45m,360s,25m,30m 120s,2h 60s'
s_h = 0
s_m = 0
s_s = 0

s_split = s.split(',')
for i in s_split:
    if 'h' in i:
        s_h += int(i[i.index('h') - 1])*60
    if 'm' in i:
        s_m += int(i[i.index('m') - 2]+i[i.index('m') - 1])
    if 's' in i:
        s_s += int(i[i.index('s') - 3]+i[i.index('s') - 2]+i[i.index('s') - 1])/60

print(s_h + s_m + s_s)
        
   


