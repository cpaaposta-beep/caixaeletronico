nome = input("Digite o nome do cliente: ")
saldo = float(input("Digite o saldo inicial: "))

saquesaprovado = 0
totalsacado = 0

while saldo > 0:
     saque = float(input("Digite o valor a ser sacado (0 para sair): "))

     if saque == 0:
           break
     else:
           if saque < 0:
                 print("Valor inválido!")
           else:
                 if saque > saldo:
                       print("Saldo Insuficiente!")
                 else:
                       saldo = saldo - saque
                       saque_aprovados = saque_aprovados + 1
                       total_sacado = total_sacad = saque

                       print("Saque Realizado Com Sucesso")
                       print("Saldo Atual: R$", saldo)


                       print("\n=== Resumo do atendimento ===")
                       print("Cliente:", nome)
                       print("Saques aprovados:", saque)
                       print("Total sacado: R$", total_sacado)
                       print("Saldo final : R$", saldo)


                       if saldo == 0:
                             print("Saldo zerado. Atendimento encerrado")
                             print("Atendimento encerrado pelo cliente")
                             


