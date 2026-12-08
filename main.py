from collections import Counter
import csv

def parse_line(part): # part chega com o log em formato de uma lista
    # deve devolver {'timestamp': 'data', 'level': 'INFO', 'ECU': 'ECU_BRAkE'}
    if len(part) < 5:
        return None

    timestamp = part[0] + ' ' + part[1]
    level = part[2]
    ecu = part[3]
    message = ' '.join(part[4:])

    return {'TIMESTAMP' : timestamp, 'LEVEL' : level,
            'ECU' : ecu, 'MESSAGE' : message} 


with open('Log_Analyzer/log.txt', encoding='utf-8') as file:
    cont_err = 0
    ecu_errors = Counter()
    registers = []


    print('=============== LOG FILE ===============')
    for line in file:
        log_line = line.split()
        reg = parse_line(log_line)
        
        
        if reg is None:
            continue

        
        registers.append(reg)
            
        if 'ERROR' == reg['LEVEL']:
            ecu_errors[reg['ECU']] += 1

        print(line.strip())
    print('========================================\n')

with open('Log_Analyzer/registers.csv', 'w', newline='', encoding='utf-8') as file:
    colunas = ['TIMESTAMP', 'LEVEL', 'ECU', 'MESSAGE']
    write_register = csv.DictWriter(file, fieldnames=colunas)

    write_register.writeheader()
    write_register.writerows(registers)


print(f'It was found {sum(ecu_errors.values())} errors')
print('ECUs errors:')
for ecu, qnt in ecu_errors.most_common():
    print(f'{ecu}: {qnt}')
    