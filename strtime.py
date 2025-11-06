from datetime import datetime, timedelta

agora = datetime.now()

formatando = agora.strftime("%d/%m/%y %H:%M:%S")

data_personalizada = datetime(2022, 1, 16, 12,30)
print("Data e Horas formatadas: ", formatando)

def data_e_hora_atuais():
    ano = agora.year
    mes = agora.month
    dia = agora.day
    hora = agora.hour
    minuto = agora.minute
    segundo = agora.second

    print(f"Ano: {ano}, Mês: {mes}, Dia {dia}, Hora{hora}, Minuto: {minuto}, Segundo{segundo}")
  
um_dia = timedelta(days=1) 
um_dia_no_futuro = agora + um_dia
um_dia_no_passado = agora - um_dia
    
print("Um dia no futuro: ", um_dia_no_futuro)
print("Um dia no passado: ", um_dia_no_passado)

outra_data = datetime(2022, 1, 10)
diferenca = agora - outra_data

print("Diferença entre datas: ", diferenca)