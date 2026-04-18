nota1 = float (input('Digite a Primeira nota :'))

nota2 = float (input('Digite a Segunda nota :'))

nota3 = float (input('Digite a Terceira nota :'))

media = (nota1 + nota2 + nota3)/3

print(f"A media das notas é: {media}")

if media >= 0 and media < 5:
    print('Você está reprovado!')
elif media>=5 and media <7:
    print('Você está de recuperação')
elif media>=7 and media<10:
    print('Você está aprovado')
elif media ==10:
    print('Voce foi aprovado com louvor!')
else :
    print('media incorreta')