from collections import Counter

def parse_line(part):
    # deve devolver {'timestamp': 'data', 'level': 'INFO', 'ECU': 'ECU_BRAkE'}
    if len(part) < 5:
        return None

    timestamp = part[0] + ' ' + part[1]
    level = part[2]
    ecu = part[3]
    message = ' '.join(part[4:])

    return {'TIMESTAMP' : timestamp, 'LEVEL' : level,
            'ECU' : ecu, 'MESSAGE' : message} 


with open('log.txt') as file:
    cont_err = 0
    ecu_errors = Counter()
    print('=============== LOG FILE ===============')
    for line in file:
        log_line = line.split()
        register = parse_line(log_line)
        
        if register is None:
            continue
        
        if 'ERROR' == register['LEVEL']:
            ecu_errors[register['ECU']] += 1

        print(line.strip())
    print('========================================\n')

print(f'Foram encontrados {sum(ecu_errors.values())} erros')
print('Erros por ECU:')
for ecu, qnt in ecu_errors.most_common():
    print(f'{ecu}: {qnt}')
    