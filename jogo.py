from random import randint
#traz a ferramenta do sorteio

tentativas= 0
#contador de tentativas começa em 0

print('Bem-vindo ao jogo de adivinhação!')
numerosorteado= randint(0,10)
#sorteio de um número

while True: #(começa o loop de repetição)

    numerousuario= int(input('Digite um número de 0 a 10: '))
    #comando ao usuário que devolve um número

    if numerousuario<0 or numerousuario>10:
        print('O número não é valido, tente novamente:')
    #condição para invalidações
        continue 
    tentativas = tentativas+1
    # conta o número de tentativas e guarda

    if numerousuario<numerosorteado:
        print('Você errou! Tente um número maior: ')
    #condição para o usuário colocar um número maior

    elif numerousuario>numerosorteado:
        print('Você errou! tente um número menor: ')
    #condição para o usuário colocar um número menor 

    else:
        print('Parabéns você acertou o número era {}! Seu número de tentativas foi de {} vezes!'.format(numerousuario,tentativas))
    #condição caso o usuário acerte

        break #termina o loop (jogo acaba!)
