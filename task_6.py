types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}


def delete_doubles():   
    s = []          #пустой список для уникальных значений
    tickets_new = {}           #новый словарь

    for key in tickets.keys():
        filtered_list = []      # список для значений словаря
        for ticket in tickets[key]:
            if ticket not in s:
                filtered_list.append(ticket)
                s.append(ticket)
        tickets_new[key] = filtered_list

    return tickets_new

def filtered_bugs(types, tickets_new):
    tickets_by_type = {}
    for key in types.keys():
        tickets_by_type[(types[key])] = tickets_new[key]      
    print(tickets_by_type)  

filtered_bugs(types, delete_doubles())